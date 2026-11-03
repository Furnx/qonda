# Next steps

Where the project stands and what comes next. Start here when picking the work back up, whether you are the owner, a collaborator or an AI assistant. Keep this file current as work happens; [AGENTS.md](../AGENTS.md) tells AI assistants when to update it, and [CONTRIBUTING.md](../CONTRIBUTING.md#picking-the-work-back-up-with-or-without-an-ai) explains how to pick the work back up.

Last updated: 2026-11-03.

## Resume here

- **Last done (2026-11-03):** patched ASP.NET Core to 10.0.14 and the SDK to 10.0.403 ([the plan](plans/aspnetcore-security-patch.md)). CI had failed on `main` since 2026-11-02, because NuGet's audit found two high-severity vulnerabilities in 10.0.12, published on 2026-10-13. Pull requests 3 and 4 were merged while CI was failing; their docs changes were fine. Merge only when CI is green. The local checks now start with `dotnet restore --force`, and the owner's new Makefile runs CI's exact commands with `make check`.
- **Before that (2026-11-03):** pull request 4. Merged branches are now deleted, so any branch other than `main` is unfinished work. See [CONTRIBUTING.md](../CONTRIBUTING.md#picking-the-work-back-up-with-or-without-an-ai).
- **Next action:** plan chunk B of the walking skeleton (a lesson from the database), and save the plan in [docs/plans/](plans/README.md) before building.
- **Why:** the walking skeleton proves each layer works end to end before features are built on it. Chunk B adds the database layer.
- **Blocked:** nothing for chunk B. The Oracle server still doesn't exist (no capacity on 2026-11-02), but it's only needed for chunk E.

## Where things stand

- The repository foundation is in place: [README](../README.md), [product brief](product-brief.md), [open questions](open-questions.md), and the [ADR guide and template](decisions/README.md).
- The GitHub remote is the private repository `Furnx/qonda`, connected as `origin` over SSH.
- Step 3, the architecture, is finished: see [architecture.md](architecture.md) and the [ADRs](decisions/README.md).
- The main stack and hosting are chosen: C# and .NET throughout, with a Blazor WebAssembly learner app, PostgreSQL, .NET's own sign-in, Gemini behind the AI gateway, Resend for email, and an always-free Oracle Cloud server (see "Decisions so far").
- Step 4, the walking skeleton, is under way. Chunk A is done: a server, the learner app and shared types, with a test and CI. Pull requests 1 (the code-style baseline), 2 (the owner's first feature), 3 and 4 (resuming without chat history) and 5 (a security patch) are merged (see "The plan").
- Run `git status` and `git log` to see what has been committed and pushed.

## Decisions so far

- **Name:** Qonda (a working name). It means "understand" in isiZulu and isiXhosa.
- **MVP scope** ([brief section 18](product-brief.md#18-mvp-scope)):
  - The primary user is an individual learner who uploads learning material on demand, so turning uploaded material into lessons is part of the MVP.
  - The team uploads the MVP's test material through that same feature.
  - Teacher features and material from schools or the Department of Basic Education are out of scope for now. The design must still leave room for them.
  - The platform is mobile-first, with other platforms later.
  - Content is two topics, for breadth: Life Sciences Grade 10 (the heart) and Physical Sciences Grade 12 (vertical projectile motion), from the CC BY versions of Siyavula's textbooks. They are built one after the other, starting with the heart. If more people join, both can be built at the same time.
  - Questions are limited to those with answers in the book or its teacher's guide. The book is the source of truth for what is correct.
  - The first deployable version is a proof of concept used by the owner and the team, without real learners. Real learners come once it gains momentum. It is still built properly, not as throwaway work.
- **AI models during development:** free for now, to see how far that goes. The owner's laptop can't run models locally (see the environment notes), so this means a hosted free tier such as Google's Gemini API. Google uses free-tier content to improve its products, so only book content and invented learner answers may go through it, never real learners' data (Q2). The owner wants costs kept at zero. But once real learners use the tutor, their answers reach the AI, so testing with real learners will need a model whose terms allow that. That may cost money (see "Decisions ahead").
- **Backend language:** C# and .NET, with other languages mixed in where needed ([ADR-0002](decisions/0002-use-csharp-and-dotnet-for-the-backend.md)).
- **Teaching rules:** enforced by a mix of code and instructions to the AI, with the uploaded material as the single source of truth ([ADR-0001](decisions/0001-enforce-teaching-rules-with-code-and-instructions.md)).
- **Lessons:** built once, in the background after an upload, and stored. Adapting to each learner happens in the tutoring ([ADR-0003](decisions/0003-build-lessons-once-after-upload.md)).
- **Backend structure:** one C# application with modules that match the building blocks. A part is split out into its own service only when there is a concrete reason ([ADR-0004](decisions/0004-one-modular-backend-split-only-when-needed.md)).
- **Repository:** all code lives in this repository for now, and may be split later if a reason appears ([ADR-0005](decisions/0005-keep-all-code-in-one-repository.md)).
- **Database:** PostgreSQL, on the same server as the app, not on Supabase or Neon ([ADR-0006](decisions/0006-use-postgresql.md), [ADR-0013](decisions/0013-host-on-an-always-free-oracle-server.md)).
- **Sign-in:** .NET's own (ASP.NET Core Identity), with accounts stored in PostgreSQL ([ADR-0007](decisions/0007-use-aspnet-core-identity.md)). Its emails go through Resend.
- **Learner app:** a web app that can be installed (a PWA) for the proof of concept, with a phone app planned later ([ADR-0008](decisions/0008-pwa-for-the-proof-of-concept.md)). Built with Blazor WebAssembly, so C# runs across the whole stack. This replaces the earlier React choice ([ADR-0011](decisions/0011-blazor-webassembly-for-the-learner-app.md), superseding [ADR-0009](decisions/0009-react-typescript-vite-for-the-learner-app.md)). Skeleton loaders soften start-up on slower phones.
- **LLM access:** the rest of the backend uses a few Qonda-specific AI operations, which the AI gateway builds on Microsoft.Extensions.AI (`IChatClient`). Gemini sits behind it for now ([ADR-0010](decisions/0010-ai-gateway-on-microsoft-extensions-ai.md)).
- **Email:** Resend, sent through SMTP (MailKit) from a domain the owner buys; delivery reports (webhooks) are added later ([ADR-0012](decisions/0012-send-email-through-resend-over-smtp.md)).
- **Serving the learner app:** one ASP.NET Core app serves the learner app and hosts the API (a Blazor Web App), with the whole app running in the browser and prerendering off for now ([ADR-0014](decisions/0014-serve-the-learner-app-as-a-blazor-web-app.md)).
- **Hosting:** an always-free Oracle Cloud server with Johannesburg as the home region, running the backend and PostgreSQL in Docker. It stays on Always Free, not Pay As You Go. The owner runs the server and accepts the risks of idle reclamation and limited capacity. The ADR lists the hosts to move to if needed ([ADR-0013](decisions/0013-host-on-an-always-free-oracle-server.md)).
- **How work is done** (decided on 2026-09-29, following the assistant's recommendation):
  - Every piece of work happens on a branch and reaches `main` through a pull request. CI runs on the pull request, and the assistant reviews it before the owner merges. GitHub's free plan can't enforce this on a private repository, so it's a habit rather than a lock.
  - A professional baseline is in place, merged as pull request 1 on 2026-09-29: an `.editorconfig` with the standard .NET conventions, the .NET analyzers at `latest-recommended`, `dotnet format` checked in CI, package versions in one `Directory.Packages.props`, and a `CONTRIBUTING.md`.
  - The repository is the source of truth, not chat history (decided on 2026-11-02, after a month away made picking the work back up hard). Every approved plan is saved in [docs/plans/](plans/README.md) before building. The "Resume here" box is updated in the same pull request as the work it describes. The instructions for AI assistants live in [AGENTS.md](../AGENTS.md), which most AI tools read, and `CLAUDE.md` points to it. Merged branches are deleted, on GitHub automatically and locally by hand, so any branch left over is unfinished work.
- **Open questions:** Q1, Q4 and Q6 are resolved, Q7 is narrowed, Q8 has progress from ADR-0001, Q11 has progress on the MVP books' licences, and Q12 was split out from Q4. Q13 (a tutor character or mascot) was added; the owner is leaning towards a funny, quirky character.

## The plan

Each step feeds the next.

4. **Walking skeleton** ← *current step*. The thinnest version of the MVP loop that runs end to end, on the heart, and deployed to the Oracle server from day one. For example, one lesson → the learner answers → the tutor responds → the result is saved. Every layer exists but does almost nothing.
   - **Agreed with the owner on 2026-09-29:**
     - sign-in comes just before deploying, with a fixed test learner on the laptop until then (ADR-0007);
     - the tutor's reply is plain at first, with streaming later;
     - the answer check is the simplest code comparison against the book's answer;
     - only the modules the path touches are built.
   - **Chunks.** Each ends with something working, and each gets its own plan, approved by the owner, before it is built:
     - **A. Tools and foundations:** built on 2026-09-29. The .NET 10 SDK and VS Code's C# Dev Kit are installed. The projects are in place: `src/Qonda.Server`, `src/Qonda.Client`, `src/Qonda.Contracts` and `tests/Qonda.Server.Tests`. `GET /api/status` is shown on the learner app's home page, and there is a start-up placeholder and a CI workflow. The build has no warnings, and the test passes locally, including CI's exact commands. CI on GitHub passed on the owner's pushes to `main`, and the owner saw the app working in a browser, both on 2026-09-29. **Done.**
     - **B. A lesson from the database** ← *next*: PostgreSQL in Docker, and the hand-written heart lesson and question stored and shown. This is the first module project (ADR-0004). It isn't planned yet; its plan goes in [docs/plans/](plans/README.md).
     - **C. Answer, check, tutor, save:** the answer checker, the AI gateway with Gemini, the tutor, and the attempt saved for the test learner.
     - **D. Sign-in** with ASP.NET Core Identity.
     - **E. Deploy** to the Oracle server over HTTPS at the domain.
   - **The Oracle server:**
     - **Account:** the owner signed up on 2026-09-28, with Johannesburg as the home region.
     - **Attempts so far:** creating the server (`qonda-server`, VM.Standard.A1.Flex, 1 OCPU, 6 GB, Ubuntu 24.04) failed with "Out of capacity" on 2026-09-28 and 2026-09-29. On 2026-11-02 the script's dry run confirmed there's still no server, and the retry script isn't running. Johannesburg has one availability domain, so there is nowhere else in the region to try.
     - **Retry script:** [deploy/oracle/create_server.py](../deploy/oracle/create_server.py) asks for the server every 2 minutes until there is capacity, and assigns the public IP itself. Its [README](../deploy/oracle/README.md) covers setup and running it. It was tested on 2026-09-29: the dry run found the network (`qonda-vcn`, created with the VCN wizard), the image and the SSH key `qonda-oracle.key.pub`, and one real attempt correctly recognised "out of capacity". The owner runs it from their own terminal while the laptop is awake.
     - **Not blocking:** the skeleton is built and run locally first, and the server is needed only when deploying. If there is still no capacity by then, use the fallbacks in [ADR-0013](decisions/0013-host-on-an-always-free-oracle-server.md): the AMD micro servers, automated retries, Pay As You Go (the owner's call), or another host.
   - Also needed during this step: a free Gemini API key for the tutor's reply, and the domain, bought before deploying. The PWA and sign-in cookies need HTTPS, which is set up for the domain.
   - The [roadmap](architecture.md#roadmap) lists the rest of this step and the stages after it.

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

1. **Optional understanding check** from the repository setup:
   - If both `apps/api/.env` and `apps/api/.env.example` are added, which one does git track, and which lines of `.gitignore` decide that?
   - If `.gitattributes` were deleted, where would things break first, and why?
   - If an accepted ADR's decision is later reversed, what happens in `docs/decisions/`, and what must not be done to the old ADR?
2. **A review of the design process, whenever the owner wants it.** This was the owner's first extensive system design, so they want to go back over every decision, be quizzed, and ask follow-up questions. Each ADR records its options and reasons; [architecture.md](architecture.md) holds the building blocks, risks and roadmap.

## Decisions ahead (not yet made)

These are recorded so the constraints are clear. No recommendation has been made; the owner makes these decisions, and each one gets an ADR.

| Decision | Constraint |
|---|---|
| Document processing and answer checking | Loosely constrained. Hosted APIs work from any language, but Python has the strongest libraries (PDF/OCR parsing, SymPy for checking algebra). |
| AI model for real learners | Needed before real learners use the tutor. Their data can't go to a free tier that trains on its inputs (Q2), so a model with suitable terms is needed, and it may cost money. Switching is a change to the AI gateway's setup (ADR-0010). |

## Working agreements

- **The owner commits and pushes.** Assistants prepare changes, but do not commit or push.
- **Sections 1–17 of the brief are the owner's original text** with only headings added. Record new decisions as new sections, or in ADRs, rather than rewriting them.
- **Question IDs are permanent.** Resolved questions move to the Resolved section with a link to where the answer is recorded.

## Environment notes

These notes are for the owner's development machine.

- **Installed:** git 2.34, GitHub CLI, Node 22, Python 3.13 (`python`), Java 25 (Temurin), Maven 3.9, Docker, and the .NET 10 SDK (10.0.403, updated on 2026-11-03 for a security patch; first installed with winget on 2026-09-29), with VS Code's C# Dev Kit. Gradle and Ollama are not installed.
- **AWS:** the owner has an account on AWS's Free plan: up to $200 in credits. The account closes 6 months after it was opened, or when the credits run out, unless it is upgraded to a paid plan. The Free plan never charges.
- **Oracle tools:** Oracle's command-line tool (3.94.1) and Python SDK are in a Python environment at `C:\Users\nkosi\.venvs\qonda-oci`, outside OneDrive. The API key and config are in `C:\Users\nkosi\.oci\`, and the server's SSH key pair is `C:\Users\nkosi\.ssh\qonda-oracle.key` and `.key.pub`. All of these stay outside the repository.
- **Hardware:** 7.7 GB of RAM, a 2-core Intel Core i3 and integrated graphics. That is too little to run useful AI models locally, and heavy editors such as IntelliJ IDEA or the full Visual Studio will feel slow.
- **Python launcher:** `py` launches Python 3.11, not 3.13. Use `python`, or give `py` an explicit version (`py -3.13`).
- **OneDrive:** the repository lives in a OneDrive-synced folder. Once `node_modules` or `.venv` exist, syncing can become slow and cause git "permission denied" errors. Moving the repository outside OneDrive is the usual fix. The owner will do that if the problem appears (decided on 2026-09-28).
- **GitHub CLI:** `gh auth status` can time out reading the system keyring. Other `gh` commands still work.
