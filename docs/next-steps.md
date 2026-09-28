# Next steps

Where the project stands and what comes next. Start here when picking the work back up, whether you are the owner, a collaborator or an AI assistant. Keep this file current as work happens; [CLAUDE.md](../CLAUDE.md) tells AI assistants when to update it.

Last updated: 2026-09-28, during the second session.

## Where things stand

- The repository foundation is in place: [README](../README.md), [product brief](product-brief.md), [open questions](open-questions.md), and the [ADR guide and template](decisions/README.md).
- The GitHub remote is the private repository `Furnx/qonda`, connected as `origin` over SSH.
- The main stack is chosen: C# and .NET throughout, with a Blazor WebAssembly learner app, PostgreSQL, .NET's own sign-in, and Gemini behind the AI gateway (see "Decisions so far"). Hosting and the email service are still open. There is no application code yet.
- Run `git status` and `git log` to see what has been committed and pushed.

## Decisions so far

- **Name:** Qonda (a working name). It means "understand" in isiZulu and isiXhosa.
- **MVP scope** ([brief section 18](product-brief.md#18-mvp-scope)):
  - The primary user is an individual learner who uploads learning material on demand, so turning uploaded material into lessons is part of the MVP.
  - The team uploads the MVP's test material through that same feature.
  - Teacher features and material from schools or the Department of Basic Education are out of scope for now. The design must still leave room for them.
  - The platform is mobile-first, with other platforms later.
  - Content is two topics, for breadth: Life Sciences Grade 10 (the heart) and Physical Sciences Grade 12 (vertical projectile motion), from the CC BY versions of Siyavula's textbooks. They are built one after the other, and the owner picks which goes first. If more people join, both can be built at the same time.
  - Questions are limited to those with answers in the book or its teacher's guide. The book is the source of truth for what is correct.
  - The first deployable version is a proof of concept used by the owner and the team, without real learners. Real learners come once it gains momentum. It is still built properly, not as throwaway work.
- **AI models during development:** free for now, to see how far that goes. The owner's laptop can't run models locally (see the environment notes), so this means a hosted free tier such as Google's Gemini API. Google uses free-tier content to improve its products, so only book content and invented learner answers may go through it, never real learners' data (Q2). The owner wants costs kept at zero. But once real learners use the tutor, their answers reach the AI, so testing with real learners will need a model whose terms allow that. That may cost money (see "Decisions ahead").
- **Backend language:** C# and .NET, with other languages mixed in where needed ([ADR-0002](decisions/0002-use-csharp-and-dotnet-for-the-backend.md)).
- **Teaching rules:** enforced by a mix of code and instructions to the AI, with the uploaded material as the single source of truth ([ADR-0001](decisions/0001-enforce-teaching-rules-with-code-and-instructions.md)).
- **Lessons:** built once, in the background after an upload, and stored. Adapting to each learner happens in the tutoring ([ADR-0003](decisions/0003-build-lessons-once-after-upload.md)).
- **Backend structure:** one C# application with modules that match the building blocks. A part is split out into its own service only when there is a concrete reason ([ADR-0004](decisions/0004-one-modular-backend-split-only-when-needed.md)).
- **Repository:** all code lives in this repository for now, and may be split later if a reason appears ([ADR-0005](decisions/0005-keep-all-code-in-one-repository.md)).
- **Database:** PostgreSQL. The host is chosen when the proof of concept is deployed, and it won't be Supabase ([ADR-0006](decisions/0006-use-postgresql.md)).
- **Sign-in:** .NET's own (ASP.NET Core Identity), with accounts stored in PostgreSQL. Emails wait until an email service is chosen ([ADR-0007](decisions/0007-use-aspnet-core-identity.md)).
- **Learner app:** a web app that can be installed (a PWA) for the proof of concept, with a phone app planned later ([ADR-0008](decisions/0008-pwa-for-the-proof-of-concept.md)). Built with Blazor WebAssembly, so C# runs across the whole stack. This replaces the earlier React choice ([ADR-0011](decisions/0011-blazor-webassembly-for-the-learner-app.md), superseding [ADR-0009](decisions/0009-react-typescript-vite-for-the-learner-app.md)). Skeleton loaders soften start-up on slower phones.
- **LLM access:** the rest of the backend uses a few Qonda-specific AI operations, which the AI gateway builds on Microsoft.Extensions.AI (`IChatClient`). Gemini sits behind it for now ([ADR-0010](decisions/0010-ai-gateway-on-microsoft-extensions-ai.md)).
- **Email:** Resend, sent through SMTP (MailKit) from a domain the owner buys; delivery reports (webhooks) are added later ([ADR-0012](decisions/0012-send-email-through-resend-over-smtp.md)).
- **Open questions:** Q1, Q4 and Q6 are resolved, Q7 is narrowed, Q8 has progress from ADR-0001, Q11 has progress on the MVP books' licences, and Q12 was split out from Q4. Q13 (a tutor character or mascot) was added; the owner is leaning towards a funny, quirky character.

## The plan

Each step feeds the next.

3. **Architecture** ← *current step*, following section 17 of the brief: components and how they interact, the MVP loop, risks and a roadmap. The output is [docs/architecture.md](architecture.md), describing the current design, plus an ADR for each technology decision. The first draft of the building blocks is written, and all three of its design choices are decided (ADR-0001, ADR-0003 and ADR-0004). The technology decisions needed so far are made. The risks and roadmap are accepted, and will be added to as new ones come up. **Hosting is being decided now**, as the last decision before step 4 (see "Decisions ahead"). The [roadmap](architecture.md#roadmap) shows the stages beyond step 4. Points raised for this step:
   - Q13 stays open only if the tutor's persona (name, personality, voice) is kept separate from its teaching rules.
   - Lessons and quiz questions generated from CC BY material must credit the source and say that it was changed (see Q11). Generated content therefore has to keep track of the material it came from.
   - The tutoring hasn't been tested yet, because step 2 is parked. Its teaching rules and the AI provider should therefore be easy to change.
4. **Walking skeleton:** the thinnest version of the MVP loop that runs end to end, on the first topic. For example, one lesson → the learner answers → the tutor responds → the result is saved. Every layer exists but does almost nothing.

## Parked for later

- **Step 2: test the riskiest assumption.** Parked on 2026-09-28 so the owner can finish setting up the project first. The owner likes the idea and wants to come back to it. Two ways of running it were discussed: a no-code test in Google AI Studio, where the owner plays the learner, or a test program in C# or Java. What has been worked out so far:
  - The owner picked the tutoring itself, where the AI guides the learner with hints and feedback, as the riskiest part of the loop: the product rides on it, and it can go wrong in many ways.
  - **Ways the tutoring could fail.** Each one becomes a test with a pass or fail rule:
    - It gives the answer away too soon, especially when the learner says "just tell me" (Q8).
    - It misjudges the learner's answer: it marks a right answer wrong or a wrong answer right, or judges the same answer differently each time (Q7).
    - It gets its own answer wrong (Q7).
    - Its hints nudge the learner in the wrong direction.
    - It backs down when a learner insists that a wrong answer is right.
    - It drifts from the book's terms and methods.
    - It mocks the learner, or praises everything.
  - **Checking the results** against the book's answers:
    - Run each chapter's exercises twice, once with the chapter attached and once without.
    - Use sample learner answers that are right, wrong, or right but written differently (such as 1 200 m and 1,2 km).
    - The owner reviews the transcripts for hint quality and tone.
  - **Numbers.** The AI can read the learner's answer and code can do the comparison. The AI can do both if the test shows it is reliable.
  - **Models.** Free, as decided for development (see "Decisions so far"). If a free model fails a test, it won't be clear whether the idea or the model is at fault.
  - **Getting the content:**
    - The Grade 12 chapter is available as a CC BY ePub.
    - For Grade 10, the website is the only working CC BY copy; its CC BY ePub download was broken on 2026-09-28.
    - Before relying on the books' answers, check the licences of Siyavula's teacher's guides.

## Waiting on the owner

Let the owner answer these before offering answers.

1. **Before step 4: pick which topic is built first.** Step 2 was going to inform this, but it is parked.
2. **Optional understanding check** from the repository setup:
   - If both `apps/api/.env` and `apps/api/.env.example` are added, which one does git track, and which lines of `.gitignore` decide that?
   - If `.gitattributes` were deleted, where would things break first, and why?
   - If an accepted ADR's decision is later reversed, what happens in `docs/decisions/`, and what must not be done to the old ADR?
3. **A review of the design process, whenever the owner wants it.** This was the owner's first extensive system design, so they want to go back over every decision, be quizzed, and ask follow-up questions. Each ADR records its options and reasons; [architecture.md](architecture.md) holds the building blocks, risks and roadmap.

## Decisions ahead (not yet made)

These are recorded so the constraints are clear. No recommendation has been made; the owner makes these decisions, and each one gets an ADR.

| Decision | Constraint |
|---|---|
| Document processing and answer checking | Loosely constrained. Hosted APIs work from any language, but Python has the strongest libraries (PDF/OCR parsing, SymPy for checking algebra). |
| AI model for real learners | Needed before real learners use the tutor. Their data can't go to a free tier that trains on its inputs (Q2), so a model with suitable terms is needed, and it may cost money. Switching is a change to the AI gateway's setup (ADR-0010). |
| Hosting (app and database) | **Being decided now**, the last decision before step 4, because a walking skeleton is ideally deployed from day one. The host runs the C# backend (including background lesson building), serves the Blazor app's static files and stores uploads. The owner's biggest concern is having to move to pay-as-you-go, where a card on file can be charged. The facts checked so far are listed below. |

### Hosting facts

Checked on 2026-09-28.

- **Not on the host:** the database (Neon), email (Resend) and AI (Gemini). Neon has no region in Africa; its nearest are Frankfurt and London.
- **AWS:** Lambda runs .NET 10, and its free allowance is 1 million requests and 400,000 GB-seconds a month. The Free plan never charges, but it closes 6 months after the account was opened unless it is upgraded.
- **Azure:**
  - Container Apps gives 2 million requests, 180,000 vCPU-seconds and 360,000 GiB-seconds free each month per subscription, with no charge while scaled to zero, and free HTTPS certificates for custom domains.
  - Static Web Apps' free plan has free HTTPS certificates, 250 MB apps, 2 custom domains and a built-in API option, with no uptime guarantee.
  - The free account must move to pay-as-you-go within 30 days to keep its free services.
  - Azure for Students gives full-time university students $100 of credit a year with no card, renewable while they study. When the credit runs out, the subscription is disabled unless it moves to pay-as-you-go.
- **Google Cloud Run:** 2 million requests, 180,000 vCPU-seconds and 360,000 GB-seconds a month. A billing account is required, and free Cloud Storage applies only in three US regions.
- **Oracle:** an always-free server with 2 cores, 12 GB of memory, 200 GB of storage and 10 TB of outbound data a month, but idle servers (under 20% use over 7 days) can be reclaimed. Oracle's docs don't say what that means. Its emails, seen only second-hand, say the server is stopped a week after a warning, can be restarted if the region has capacity, and that upgrading to Pay As You Go prevents it. Always-free resources must be in the home region chosen at sign-up. Oracle has a Johannesburg region, with one availability domain. The docs acknowledge "out of host capacity" errors for always-free servers; the advice is to try another availability domain or wait. The A1 server has an Arm processor; the two AMD micro servers have 1 GB of memory each. Five volume backups are free. When the 30-day trial ends without an upgrade, Object Storage over 20 GB is deleted.
- **Render:** free services sleep after 15 idle minutes and take about a minute to wake, lose their files on restart, and block outbound email ports, so Resend over SMTP wouldn't work there. A payment method is optional. Without one, Render suspends free services that use up their bandwidth instead of billing.
- **Cloudflare:** Workers run JavaScript, TypeScript, Python and Rust, not .NET. Containers need the Workers Paid plan at $5 a month. Pages hosts static sites for free: 500 builds a month, 20,000 files, 25 MiB per file and 100 custom domains.
- **Koyeb:** no longer has a free plan for running apps, only a small free Postgres database.

## Working agreements

- **The owner commits and pushes.** Assistants prepare changes, but do not commit or push.
- **Sections 1–17 of the brief are the owner's original text** with only headings added. Record new decisions as new sections, or in ADRs, rather than rewriting them.
- **Question IDs are permanent.** Resolved questions move to the Resolved section with a link to where the answer is recorded.

## Environment notes

These notes are for the owner's development machine.

- **Installed:** git 2.34, GitHub CLI, Node 22, Python 3.13 (`python`), Java 25 (Temurin), Maven 3.9 and Docker. .NET, Gradle and Ollama are not installed.
- **AWS:** the owner has an account on AWS's Free plan: up to $200 in credits. The account closes 6 months after it was opened, or when the credits run out, unless it is upgraded to a paid plan. The Free plan never charges.
- **Hardware:** 7.7 GB of RAM, a 2-core Intel Core i3 and integrated graphics. That is too little to run useful AI models locally, and heavy editors such as IntelliJ IDEA or the full Visual Studio will feel slow.
- **Python launcher:** `py` launches Python 3.11, not 3.13. Use `python`, or give `py` an explicit version (`py -3.13`).
- **OneDrive:** the repository lives in a OneDrive-synced folder. Once `node_modules` or `.venv` exist, syncing can become slow and cause git "permission denied" errors. Moving the repository outside OneDrive is the usual fix. The owner will do that if the problem appears (decided on 2026-09-28).
- **GitHub CLI:** `gh auth status` can time out reading the system keyring. Other `gh` commands still work.
