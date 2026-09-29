"""Create Qonda's always-free Oracle server, retrying until there is capacity.

Oracle often has no free Arm (A1) servers available in Johannesburg, and the
region has only one availability domain, so there is nowhere else to try.
This script asks for the server every few minutes. It stops as soon as the
server exists, or on any error that retrying can't fix.

Setup and usage are in README.md next to this file. Why Qonda runs on Oracle
is in docs/decisions/0013-host-on-an-always-free-oracle-server.md.
"""

import argparse
import sys
import time
from datetime import datetime
from pathlib import Path

import oci

# The server, as chosen in the console on 2026-09-28.
SERVER_NAME = "qonda-server"
VNIC_NAME = "qonda-vnic"
VCN_NAME = "qonda-vcn"
SHAPE = "VM.Standard.A1.Flex"
OCPUS = 1
MEMORY_GB = 6
IMAGE_OS = "Canonical Ubuntu"
IMAGE_OS_VERSION = "24.04"

# Always Free covers 2 OCPUs and 12 GB of A1 in total. Anything bigger would
# use the trial credit and be deleted when the trial ends.
MAX_FREE_OCPUS = 2
MAX_FREE_MEMORY_GB = 12

DEFAULT_WAIT_SECONDS = 120
MAX_WAIT_SECONDS = 15 * 60


def log(message):
    print(f"[{datetime.now():%Y-%m-%d %H:%M:%S}] {message}", flush=True)


def read_ssh_public_key(path):
    key = Path(path).expanduser().read_text().strip()
    # Refuse a private key passed by mistake: it must never leave the laptop.
    if "PRIVATE KEY" in key or not key.startswith("ssh-"):
        sys.exit(f"{path} doesn't look like an SSH public key. Use the .pub file.")
    return key


# --- Finding what the server needs, by name, so no account IDs live in the repo ---

def find_availability_domain(identity, tenancy_id):
    # Johannesburg has a single availability domain.
    return identity.list_availability_domains(tenancy_id).data[0].name


def find_public_subnet(network, compartment_id):
    vcns = network.list_vcns(compartment_id, display_name=VCN_NAME).data
    if len(vcns) != 1:
        sys.exit(f"Expected one network called {VCN_NAME}, found {len(vcns)}.")
    subnets = network.list_subnets(compartment_id, vcn_id=vcns[0].id).data
    public = [s for s in subnets if not s.prohibit_public_ip_on_vnic]
    if len(public) != 1:
        sys.exit(f"Expected one public subnet in {VCN_NAME}, found {len(public)}.")
    return public[0]


def find_latest_image(compute, compartment_id):
    images = compute.list_images(
        compartment_id,
        operating_system=IMAGE_OS,
        operating_system_version=IMAGE_OS_VERSION,
        shape=SHAPE,  # only images that run on the Arm shape
        sort_by="TIMECREATED",
        sort_order="DESC",
    ).data
    if not images:
        sys.exit(f"No {IMAGE_OS} {IMAGE_OS_VERSION} image found for {SHAPE}.")
    return images[0]


def find_existing_server(compute, compartment_id):
    instances = compute.list_instances(compartment_id, display_name=SERVER_NAME).data
    alive = [i for i in instances if i.lifecycle_state not in ("TERMINATING", "TERMINATED")]
    return alive[0] if alive else None


# --- The request, and the retry loop ---

def build_launch_details(compartment_id, availability_domain, subnet, image, ssh_public_key):
    models = oci.core.models
    return models.LaunchInstanceDetails(
        compartment_id=compartment_id,
        availability_domain=availability_domain,
        display_name=SERVER_NAME,
        shape=SHAPE,
        shape_config=models.LaunchInstanceShapeConfigDetails(ocpus=OCPUS, memory_in_gbs=MEMORY_GB),
        source_details=models.InstanceSourceViaImageDetails(image_id=image.id),
        create_vnic_details=models.CreateVnicDetails(
            subnet_id=subnet.id,
            assign_public_ip=True,
            display_name=VNIC_NAME,
            hostname_label=SERVER_NAME,
        ),
        metadata={"ssh_authorized_keys": ssh_public_key},
        is_pv_encryption_in_transit_enabled=True,
        # Only the newer, authenticated metadata endpoint (the console's "authorization header").
        instance_options=models.InstanceOptions(are_legacy_imds_endpoints_disabled=True),
        # Restart by itself after Oracle's maintenance, instead of coming back stopped.
        availability_config=models.LaunchInstanceAvailabilityConfigDetails(
            recovery_action="RESTORE_INSTANCE",
        ),
    )


def is_out_of_capacity(error):
    return error.status == 500 and "capacity" in error.message.lower()


def launch_with_retries(compute, compartment_id, details, wait_seconds):
    attempt = 0
    backoff = wait_seconds
    while True:
        attempt += 1
        try:
            # Checked before every attempt: if an earlier request created the server
            # but its reply was lost to a dropped connection, this avoids a second one.
            existing = find_existing_server(compute, compartment_id)
            if existing:
                return existing
            # Oracle's library would otherwise retry some errors by itself.
            # This loop decides instead.
            return compute.launch_instance(details, retry_strategy=oci.retry.NoneRetryStrategy()).data
        except oci.exceptions.ServiceError as error:
            if is_out_of_capacity(error):
                backoff = wait_seconds
                log(f"Attempt {attempt}: out of capacity. Trying again in {backoff} seconds.")
            elif error.status == 429:
                backoff = min(backoff * 2, MAX_WAIT_SECONDS)
                log(f"Attempt {attempt}: too many requests. Waiting {backoff} seconds.")
            else:
                raise  # a permanent error: retrying won't fix it
        except (oci.exceptions.RequestException, oci.exceptions.ConnectTimeout) as error:
            backoff = wait_seconds
            log(f"Attempt {attempt}: couldn't reach Oracle ({type(error).__name__}). "
                f"Trying again in {backoff} seconds.")
        time.sleep(backoff)


def wait_until_running(compute, network, compartment_id, instance):
    log(f"{instance.display_name} was created ({instance.lifecycle_state}). Waiting for it to start.")
    response = oci.wait_until(compute, compute.get_instance(instance.id),
                              "lifecycle_state", "RUNNING", max_wait_seconds=15 * 60)
    instance = response.data
    attachment = compute.list_vnic_attachments(compartment_id, instance_id=instance.id).data[0]
    public_ip = network.get_vnic(attachment.vnic_id).data.public_ip
    return instance, public_ip


def main():
    parser = argparse.ArgumentParser(
        description="Create Qonda's always-free Oracle server, retrying until there is capacity.")
    parser.add_argument("--ssh-key", required=True,
                        help="path to the SSH public key (.pub) allowed to log in")
    parser.add_argument("--wait", type=int, default=DEFAULT_WAIT_SECONDS,
                        help="seconds between attempts (default: %(default)s, minimum 60)")
    parser.add_argument("--dry-run", action="store_true",
                        help="show what would be created, without creating it")
    args = parser.parse_args()

    if OCPUS > MAX_FREE_OCPUS or MEMORY_GB > MAX_FREE_MEMORY_GB:
        sys.exit("The server is bigger than Always Free allows.")
    if args.wait < 60:
        sys.exit("Wait at least 60 seconds between attempts.")

    ssh_public_key = read_ssh_public_key(args.ssh_key)
    config = oci.config.from_file()  # ~/.oci/config
    compartment_id = config["tenancy"]  # the root compartment
    identity = oci.identity.IdentityClient(config)
    compute = oci.core.ComputeClient(config)
    network = oci.core.VirtualNetworkClient(config)

    existing = find_existing_server(compute, compartment_id)
    if existing:
        log(f"{SERVER_NAME} already exists ({existing.lifecycle_state}). Nothing to do.")
        return

    availability_domain = find_availability_domain(identity, compartment_id)
    subnet = find_public_subnet(network, compartment_id)
    image = find_latest_image(compute, compartment_id)
    log(f"Server:  {SERVER_NAME}, {SHAPE}, {OCPUS} OCPU, {MEMORY_GB} GB")
    log(f"Image:   {image.display_name}")
    log(f"Where:   {availability_domain}, subnet '{subnet.display_name}' "
        f"({subnet.cidr_block}, DNS label: {subnet.dns_label})")
    log(f"SSH key: {args.ssh_key}")

    details = build_launch_details(compartment_id, availability_domain, subnet, image, ssh_public_key)
    if args.dry_run:
        log("Dry run: nothing was created.")
        return

    log(f"Asking for the server every {args.wait} seconds. Press Ctrl+C to stop.")
    instance = launch_with_retries(compute, compartment_id, details, args.wait)
    instance, public_ip = wait_until_running(compute, network, compartment_id, instance)
    log(f"{SERVER_NAME} is {instance.lifecycle_state}. Public IP: {public_ip}")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        log("Stopped.")
        sys.exit(130)
    except oci.exceptions.ServiceError as error:
        log(f"Oracle refused the request ({error.status} {error.code}): {error.message}")
        log("This isn't a capacity problem, so retrying won't help. The script has stopped.")
        sys.exit(1)
