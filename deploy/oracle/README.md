# Oracle server tools

Everything specific to hosting Qonda on Oracle Cloud lives in this folder ([ADR-0013](../../docs/decisions/0013-host-on-an-always-free-oracle-server.md)). The app itself doesn't know where it runs.

## create_server.py

Creates Qonda's always-free server, `qonda-server`, in Johannesburg. Oracle often has no free Arm servers available there, so the script keeps asking every few minutes until it gets one.

- It retries only temporary problems: no capacity, too many requests, or a dropped connection. Any other error stops it, because retrying won't fix it.
- It never creates a second server. If `qonda-server` already exists, it does nothing.
- It stays within Always Free: 1 OCPU and 6 GB of memory, out of the free 2 OCPUs and 12 GB.
- It finds the network, image and availability domain by name, so no account IDs are stored in the repository.

### One-time setup

1. **Network:** create `qonda-vcn` in the console with the VCN wizard's "Create VCN with Internet Connectivity" option.
2. **API key:** in the console, go to Profile → User settings → API Keys → Add API Key, and generate a key pair.
   - Save the private key as `~/.oci/oci_api_key.pem` and the configuration file preview as `~/.oci/config`, with `key_file=~/.oci/oci_api_key.pem`.
   - Both stay outside the repository. Anyone with the private key can control the Oracle account.
3. **Python environment,** outside OneDrive (in PowerShell, from the repository root):

   ```powershell
   python -m venv "$env:USERPROFILE\.venvs\qonda-oci"
   & "$env:USERPROFILE\.venvs\qonda-oci\Scripts\python" -m pip install -r deploy/oracle/requirements.txt
   ```

### Running it

From the repository root, in PowerShell. First a dry run, which shows what would be created without creating anything:

```powershell
& "$env:USERPROFILE\.venvs\qonda-oci\Scripts\python" deploy/oracle/create_server.py --ssh-key "$env:USERPROFILE\.ssh\qonda-oracle.key.pub" --dry-run
```

Then the real run, without `--dry-run`. Add `--wait 300` to try every 5 minutes instead of every 2.

- **Stop it** with Ctrl+C. It's safe to run again later.
- **Keep the laptop awake** while it runs: plug it in, and set sleep to "Never" in Settings → System → Power. A sleeping laptop pauses the script.
- **When it succeeds,** it prints the server's public IP address.
