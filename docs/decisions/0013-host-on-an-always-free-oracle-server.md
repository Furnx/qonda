# ADR-0013: Host the app and its database on an always-free Oracle Cloud server in Johannesburg

- **Status:** Accepted
- **Date:** 2026-09-28
- **Deciders:** the owner
- **Related:** Q2, Q12; [ADR-0003](0003-build-lessons-once-after-upload.md) (lessons built in the background), [ADR-0006](0006-use-postgresql.md) (PostgreSQL), [ADR-0011](0011-blazor-webassembly-for-the-learner-app.md) (Blazor WebAssembly), [ADR-0012](0012-send-email-through-resend-over-smtp.md) (email over SMTP)

## Context

The walking skeleton (step 4) is deployed from day one, so hosting is decided before it. The host has to:

- run the C# backend, including lesson building in the background after an upload ([ADR-0003](0003-build-lessons-once-after-upload.md));
- serve the Blazor app's files ([ADR-0011](0011-blazor-webassembly-for-the-learner-app.md));
- keep uploaded files;
- reach PostgreSQL ([ADR-0006](0006-use-postgresql.md)), Resend over SMTP ([ADR-0012](0012-send-email-through-resend-over-smtp.md)) and Gemini.

Other forces:

- **Cost.** Costs should stay at zero, apart from the domain. The owner's biggest concern is pay-as-you-go: a card on file that is charged when use goes over a free allowance.
- **Learners are in South Africa,** many on slow phones and connections (Q12). Neon, the managed PostgreSQL host considered in ADR-0006, has no region in Africa; its nearest are Frankfurt and London.
- **One developer, learning a new stack.**
- **The first deployment is a proof of concept** used by the owner and the team (brief section 18), so it may sit idle for days.

The facts below were checked on 2026-09-28, mostly in the providers' own documentation. Where a fact came from elsewhere, it says so.

## Options considered

### Option 1: AWS Lambda

The owner already has an AWS account on the Free plan.

- Pros:
  - Lambda runs .NET 10, with 1 million requests and 400,000 GB-seconds free a month.
  - The Free plan never charges.
- Cons:
  - The Free plan closes 6 months after the account was opened, unless it is upgraded to a paid plan.
  - The app needs an adapter to run on Lambda. Each run has a time limit, so background lesson building needs a different design.
  - Cold starts after idle time.

### Option 2: Azure Container Apps

The whole app in one Docker container, which scales to zero when idle.

- Pros:
  - 2 million requests, 180,000 vCPU-seconds and 360,000 GiB-seconds free a month per subscription, with no charge while scaled to zero.
  - Free HTTPS certificates for custom domains.
  - No server to run.
  - In the assistant's judgement, Azure is the cloud most .NET jobs expect.
- Cons:
  - The free account must move to pay-as-you-go within 30 days to keep its free services.
  - Cold starts after idle time, and background work can be cut off when the app scales to zero.
  - Uploads can't be kept in the container, because its disk is wiped on restart.
  - Azure for Students avoids the card, with $100 of credit a year, but only for full-time university students. When the credit runs out, the subscription is disabled unless it moves to pay-as-you-go.

### Option 3: Google Cloud Run

Much like option 2.

- Pros: 2 million requests, 180,000 vCPU-seconds and 360,000 GB-seconds free a month.
- Cons:
  - A billing account, and so a card, is required.
  - Free Cloud Storage applies only in three US regions.
  - The same cold starts and cut-off background work as option 2.

### Option 4: Oracle Cloud Always Free

A server that stays on, with everything running on it in Docker.

- Pros:
  - An Arm server with 2 cores and 12 GB of memory (1,500 OCPU hours and 9,000 GB hours a month). It also has 200 GB of block storage, five volume backups and 10 TB of outbound data a month, for the life of the account.
  - Nothing is charged unless the account is upgraded.
  - It is always on, so there are no cold starts, and background lesson building is never cut off.
  - Oracle has a Johannesburg region, so the app and the database can sit near learners, and their data can stay in South Africa.
  - PostgreSQL can run on the same server.
  - Deep practice with Linux, Docker and running a server.
- Cons:
  - **Idle servers can be reclaimed.** A server counts as idle when, over 7 days, CPU use (95th percentile), network use and memory use (A1 only) are all under 20%. The docs don't say what reclaiming means. Oracle's emails, seen only second-hand, say the server is stopped a week after a warning, can be restarted if the region has capacity, and that upgrading to Pay As You Go prevents it.
  - **Capacity.** The docs acknowledge "out of host capacity" errors for always-free servers; the advice is to try another availability domain or wait. Johannesburg has one availability domain. Whether A1 servers can be had there was not confirmed.
  - Always-free resources must be in the home region chosen at sign-up.
  - The owner runs the server: updates, firewalls, HTTPS, deploys, monitoring, backups and security.
  - **One machine.** If it fails, or the account is closed, everything goes at once. Free accounts being closed without explanation is widely reported, but the reports are anecdotes.
  - The Arm processor means Docker images must be built for Arm.
  - The 30-day trial that comes with sign-up ($300 of credit) can catch resources that aren't Always Free. When it ends, paid resources are reclaimed, and A1 servers beyond the always-free limits are deleted after 30 days. If Object Storage holds more than 20 GB, all of it is deleted.
  - Sign-up needs a card, and usually a mobile number, for verification. Oracle says the card is not charged unless the account is upgraded.

### Option 5: Render's free plan

- Pros: no card needed. Without one, Render suspends services instead of billing.
- Cons:
  - Services sleep after 15 idle minutes and take about a minute to wake.
  - Files are lost on restart.
  - Outbound email ports are blocked, so Resend over SMTP ([ADR-0012](0012-send-email-through-resend-over-smtp.md)) wouldn't work.
  - Whether the free plan runs Docker, which .NET would need there, was not confirmed.

### Other options

- **Cloudflare:** Pages hosts static sites for free (500 builds a month, 20,000 files, 25 MiB per file), so it could serve the Blazor app's files. It can't run the backend for free: Workers don't run .NET, and Containers need the Workers Paid plan at $5 a month.
- **Koyeb:** no longer has a free plan for running apps.
- **The owner's laptop, reached through Cloudflare Tunnel:** only up while the laptop is on and awake. Not checked.

## Decision

Option 4: an always-free Oracle Cloud server, with Johannesburg as the home region. The backend, which also serves the Blazor app's files, and PostgreSQL run in Docker containers on it, and uploads are kept on its disk. The account stays on Always Free and is not upgraded to Pay As You Go.

It won because it costs nothing without pay-as-you-go, it stays on, and it puts the app and the data near learners. The owner accepts running the server, and the risks of reclamation and capacity. The assistant had recommended Azure Container Apps, which lost because keeping its free services means moving to pay-as-you-go within 30 days.

This also settles where PostgreSQL runs, which ADR-0006 left open: on the same server, not on Neon.

## Consequences

- **Test capacity early.** Signing up, with Johannesburg as the home region, and creating the A1 server are the first tasks of step 4. Capacity there is unconfirmed, and the home region is chosen only once. If no A1 server can be created, the choices are to wait and retry, to use the two AMD micro servers (1 GB of memory each) for the skeleton, or to move to one of the options above.
- **The owner runs the server.** Step 4 covers:
  - operating-system and security updates;
  - remote access (SSH) with keys only;
  - both firewalls, Oracle's network rules and the server's own;
  - HTTPS for the domain;
  - automatic restarts;
  - an uptime monitor.

  The specific tools, such as the one that handles HTTPS, are chosen then. They are easy to change and don't need ADRs.
- **The server can be rebuilt.** Its setup lives in the repository, so only the database and the uploads exist solely on the server.
- **Backups.** Oracle's five free volume backups are inside Oracle, so they don't protect against losing the account. Before real learners arrive, database backups must also go somewhere outside Oracle.
- **Deploys.** Docker images must be built for Arm, for example in GitHub Actions, because the owner's laptop is Intel.
- **Email.** Oracle blocks outbound port 25 for tenancies created after 23 June 2021. It doesn't mention ports 587 or 465, which Resend's SMTP can use. Sending is tested during setup.
- **Reclamation.**
  - Size the server close to what it needs. By Oracle's definition, a server using more than 20% of its memory isn't idle. That is a reading of the rule, not something Oracle confirms.
  - Don't fake load to look busy.
  - If the server is stopped anyway, restart it. If that keeps happening, upgrade to Pay As You Go with a budget alert, or move.
- **Start-up.** The server and the database never sleep, so on a first visit only Blazor's own start-up remains (ADR-0011, Q12).
- **ADR-0011's reasoning.** It ruled out Blazor's live-server mode partly because serverless hosting doesn't suit it, and that reason no longer applies. Its other reason, unreliable mobile connections, still stands, so that decision is unchanged.
- **Learners' data (Q2).** The database stays in South Africa, and securing it is the owner's job. Resend and the AI provider still keep data elsewhere.
- **Moving later.** Everything runs in Docker, so moving the app means redeploying it, and the database moves with a PostgreSQL dump and restore. Options to move to, as checked on 2026-09-28:
  - Azure Container Apps (pay-as-you-go);
  - Google Cloud Run (a billing account);
  - Azure for Students, if the owner is a full-time university student;
  - Neon for the database;
  - Render, using Resend's API instead of SMTP;
  - Cloudflare Pages for the Blazor app's files.
- **What would make us revisit this:**
  - the server keeps being reclaimed;
  - no A1 server can be had in Johannesburg;
  - running the server takes too much time from building Qonda;
  - real learners need more reliability than one server gives.
