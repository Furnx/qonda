# Architecture

How Qonda is put together: the main building blocks, what each one is responsible for, and how the MVP loop moves through them. This file describes the current design. The reasoning behind significant decisions is recorded in the [ADRs](decisions/README.md).

**Status:** first draft, 2026-09-28. All three of its design choices have been decided. The building blocks are technology-neutral. The technologies chosen for them are summarised under "Technology", and each has an ADR explaining why. The risks and the roadmap were accepted by the owner on 2026-09-28, to be added to as new ones come up.

## Design principles

These come from the [product brief](product-brief.md) and the decisions made so far.

- **The AI is one part of the system, not the whole of it** (brief section 14). Anything that doesn't need AI, such as who a learner is and what they have covered, is handled without it.
- **The uploaded material is the single source of truth.** The tutor teaches from the learner's material and checks answers against the book's answers. Where the AI's general knowledge differs from the material, the material wins ([brief section 18](product-brief.md#18-mvp-scope), Q7, [ADR-0001](decisions/0001-enforce-teaching-rules-with-code-and-instructions.md)).
- **Teaching rules and persona are separate.** The rules decide what the tutor does next. The persona only decides how it sounds (Q13).
- **Curriculum and content are data, not code** (brief section 10). Adding the second MVP topic should need new content only.
- **The AI provider can be swapped** (brief section 17). During development the models run on free tiers, so no real learner's data may reach them (Q2).
- **The app doesn't know where it runs.** Everything specific to the host, such as the server setup, the deploy workflow and HTTPS, is kept in one place. The app reads settings such as the database address from configuration, not from code. Changing hosts then touches only that place and the settings ([ADR-0013](decisions/0013-host-on-an-always-free-oracle-server.md)).
- **Temporary and lasting memory are kept apart** (brief section 9). A tutoring conversation is temporary context. What a learner has mastered is lasting progress.
- **Everything generated remembers its source.** Lessons and questions record the passage they came from, so they can credit it as the CC BY licence requires (Q11).
- **Room for teachers, schools and the Department of Basic Education later** (brief section 12), without building any of it now.

## The building blocks

```mermaid
flowchart TD
    app["Learner app<br/>(phone-first)"] --> api["Backend API<br/>and accounts"]
    api --> catalogue["Curriculum catalogue"]
    api --> intake["Material intake"]
    api --> lessons["Lessons and questions"]
    api --> tutor["Tutor<br/>teaching rules + persona"]
    api --> progress["Progress tracker"]
    tutor --> checker["Answer checker"]
    lessons --> checker
    tutor --> progress
    lessons --> progress
    intake --> gateway["AI gateway"]
    lessons --> gateway
    tutor --> gateway
    checker --> gateway
    gateway --> provider["AI provider<br/>(free tier for now)"]
```

The diagram leaves out two things. Every block keeps its records in the database and its files in file storage. Security, privacy and observability apply to all of them.

| Building block | What it does | Covers (brief section 14) |
|---|---|---|
| Learner app | What the learner uses on their phone: upload material, work through lessons, answer questions, talk to the tutor, take quizzes and see their progress. It holds no teaching logic of its own. | Frontend |
| Backend API and accounts | The only way into the system. It checks who the learner is and passes each request to the right block. It holds the learner's account, grade, subjects and consent status (Q2). The MVP has learners only; roles for teachers and schools come later. | Backend, authentication, user/learner profiles |
| Curriculum catalogue | Grades, subjects and topics, stored as data rather than code, and aligned with CAPS where that applies (brief section 10). | Educational content |
| Material intake | Takes in uploaded material and keeps the original. Records where it came from, its licence and who may see it. Extracts the text and images, splits them into sections, and finds the exercises and their answers. | Document ingestion, content processing, retrieval |
| Lessons and questions | Turns sections into bite-sized lessons (brief section 6) and keeps a bank of questions with the book's answers (brief section 18). Builds quizzes from the bank. Lessons and questions are built once, in the background after an upload, and stored ([ADR-0003](decisions/0003-build-lessons-once-after-upload.md)). Every lesson and question records the passage it came from (Q11). | Educational content, quiz generation |
| Tutor | Runs the conversation while a learner works on a question. Its **teaching rules** decide the next move: a question, a hint, a bigger hint, an explanation or the solution (brief sections 4 and 15, Q8). Its **persona** decides only how that move sounds (Q13). It uses the relevant passage of the material, so it stays consistent with the book. Its rules are enforced partly in code and partly through the AI's instructions ([ADR-0001](decisions/0001-enforce-teaching-rules-with-code-and-instructions.md)). | Tutoring logic, retrieval |
| Answer checker | Decides whether a learner's answer is right by comparing it with the book's answer (Q7). For a number with a unit, the AI can read the learner's answer and code compares it. For a written explanation, the AI judges it against the book's answer. It is kept separate from the tutor so it can be tested on its own. | Tutoring logic |
| Progress tracker | Records every attempt, hint and quiz result, and works out what the learner knows and what needs more work (brief section 9). | Progress tracking |
| AI gateway | The only block that talks to AI providers. The other blocks ask it for AI work through one interface of our own, so the provider can be swapped (brief section 17). It also handles keys, request limits and cost, and stops real learners' data from reaching a free tier. | AI/LLM services |
| Database and file storage | The database holds the records listed under "Main records". File storage holds uploaded originals and images. | Database, storage |
| Security, privacy and observability | Apply across every block. They cover sign-in and permissions, consent and data rules (Q2), and safeguarding (Q3). They also cover treating uploaded text as material, never as instructions (Q8). For observability: logs, error tracking and AI cost. | Security, observability |

## How the MVP loop moves through the blocks

This follows the loop in brief section 13.

1. **Material is uploaded.** For the MVP, the team uploads a CC BY chapter through the learner app. Material intake keeps the original in file storage, records its source and licence, and links it to a topic in the curriculum catalogue.
2. **The AI understands the material.** Material intake extracts the text and images, splits them into sections, and finds the exercises and their answers. Where it needs AI, for example to work out which concept a section teaches, it goes through the AI gateway.
3. **The learner receives a lesson.** Straight after the upload, lessons and questions turns the sections into short lessons, each crediting the passage it came from, and stores them ([ADR-0003](decisions/0003-build-lessons-once-after-upload.md)). The learner is given one of these stored lessons.
4. **The learner attempts questions.** The learner answers a question in the app.
5. **The AI tutors the learner.** The tutor goes through these steps:
   1. It asks the answer checker whether the answer is right.
   2. The teaching rules pick the next move from that verdict and from what has happened so far.
   3. The AI gateway phrases the move in the persona's voice, using the relevant passage from the material.
   4. The progress tracker records the attempt, the verdict and any hints.
6. **The learner takes a quiz.** Lessons and questions builds a quiz from the question bank, covering what the learner has worked through. The answer checker marks it.
7. **Progress is saved.** The progress tracker updates what the learner knows, and the app shows it.

## Main records

The data is strongly relational: most records point to others.

| Record | What it holds |
|---|---|
| Learner | Account, grade, subjects and consent status (Q2). |
| Curriculum item | A grade, subject or topic, arranged as grade → subject → topic. |
| Material | One uploaded source: the original file, who uploaded it, its source and licence, who may see it and the topic it belongs to. |
| Section | A passage of processed material, with its text and images. |
| Lesson | A bite-sized unit that teaches one idea, linked to the sections it came from. |
| Question | The question, the book's answer, the kind of answer expected and the section it came from. The kind of answer is a number with a unit, a short answer or an explanation. |
| Attempt | A learner's answer to a question, the checker's verdict and the hints used. |
| Conversation | The messages of one tutoring session. This is temporary context; how long it is kept is part of Q2. |
| Progress | How well a learner knows each topic, built up from attempts and quiz results. This is lasting. |

## Design choices

The draft started with three design choices, and all three are now decided. The options considered and the reasons for each choice are in the ADRs.

### 1. One application, or separate services? (decided)

One C# application, divided into modules that match the building blocks, with enforced boundaries between them. A part is split out into its own service only when there is a concrete reason, such as needing a library that only another language has ([ADR-0004](decisions/0004-one-modular-backend-split-only-when-needed.md)).

Where the application runs was decided separately: in Docker on an always-free Oracle Cloud server ([ADR-0013](decisions/0013-host-on-an-always-free-oracle-server.md)).

### 2. When are lessons and questions generated? (decided)

Once, straight from the uploaded material, after it is uploaded, and then stored. Adapting to each learner happens in the tutoring rather than in the lesson text. The options and reasons are in [ADR-0003](decisions/0003-build-lessons-once-after-upload.md).

### 3. How are the teaching rules enforced? (decided)

By a mix of code and instructions to the AI, as long as the uploaded material stays the single source of truth. The options and reasons are in [ADR-0001](decisions/0001-enforce-teaching-rules-with-code-and-instructions.md). Which rules go into code will be settled when the tutor is designed in detail.

## Technology

A summary of what was chosen. The reasons, and the options that lost, are in the ADRs.

| Part | Choice | ADR |
|---|---|---|
| Backend | C# on .NET 10, as one application with modules that match the building blocks | [0002](decisions/0002-use-csharp-and-dotnet-for-the-backend.md), [0004](decisions/0004-one-modular-backend-split-only-when-needed.md) |
| Learner app | Blazor WebAssembly, served by the backend as a Blazor Web App, with prerendering off for now. Built as an installable web app (PWA). A phone app comes later | [0008](decisions/0008-pwa-for-the-proof-of-concept.md), [0011](decisions/0011-blazor-webassembly-for-the-learner-app.md), [0014](decisions/0014-serve-the-learner-app-as-a-blazor-web-app.md) |
| Database | PostgreSQL, through Entity Framework Core, on the same server as the backend | [0006](decisions/0006-use-postgresql.md), [0013](decisions/0013-host-on-an-always-free-oracle-server.md) |
| Sign-in | ASP.NET Core Identity, with accounts in PostgreSQL | [0007](decisions/0007-use-aspnet-core-identity.md) |
| AI gateway | Qonda's own AI operations, built on Microsoft.Extensions.AI. Gemini's free tier during development | [0010](decisions/0010-ai-gateway-on-microsoft-extensions-ai.md) |
| Email | Resend, sent through SMTP with MailKit, from Qonda's own domain | [0012](decisions/0012-send-email-through-resend-over-smtp.md) |
| Teaching rules | Enforced by a mix of code and instructions to the AI | [0001](decisions/0001-enforce-teaching-rules-with-code-and-instructions.md) |
| Lessons | Built once, in the background after an upload, and stored | [0003](decisions/0003-build-lessons-once-after-upload.md) |
| Code | One repository | [0005](decisions/0005-keep-all-code-in-one-repository.md) |
| Hosting | An always-free Oracle Cloud server in Johannesburg, running the backend and PostgreSQL in Docker, and keeping uploads on its disk | [0013](decisions/0013-host-on-an-always-free-oracle-server.md) |

## Risks

Ordered from most to least serious for the proof of concept.

| Risk | Why it matters | What the design already does | Still needed |
|---|---|---|---|
| **The tutor teaches badly.** It gives answers away, misjudges answers, gets its own answers wrong, hints in the wrong direction or backs down (Q7, Q8) | The owner picked this as the riskiest part: the product rides on it. It hasn't been tested, because step 2 is parked | Teaching rules partly in code (ADR-0001); a separate answer checker; the material as the single source of truth; a provider that can be swapped (ADR-0010) | The conversation tests from the parked step 2, before real learners |
| **Free tiers change or end.** Gemini, Oracle's Always Free and Resend | A service changing its terms could stop Qonda or cost money | Portable choices: Docker, PostgreSQL, SMTP and `IChatClient`, so each can be moved or swapped without rewriting code | Check the terms again before each milestone. Set budget alerts on anything with a card attached |
| **A free AI model is too weak or too limited** | Poor tutoring from a weak model looks like a failure of the idea | Swapping the model is a setup change (ADR-0010) | A small paid test if results are unclear |
| **Uploaded material isn't understood well.** Diagrams (important for the heart), and exercises and answers not found reliably | Lessons and answer checks are only as good as what intake extracts | Start with clean CC BY web and ePub chapters. The team reviews lessons (ADR-0003). A Python service is allowed if needed (ADR-0004) | Check the licences of the teacher's guides. Decide on document processing when intake is built |
| **Slow start-up on budget phones** (ADR-0011) | Learners on slow phones wait on every cold start | Skeleton loaders, trimming, and prerendering as an option | Measure on a budget phone, and set a performance budget (Q12) |
| **Running our own server** ([ADR-0013](decisions/0013-host-on-an-always-free-oracle-server.md)). Oracle may stop it when idle, an always-free server may not be available in Johannesburg, and security, updates and backups are the owner's job | Everything, including the database, is on one machine | Everything runs in Docker, so the app can be rebuilt or moved. The account is never charged | Create the server early in step 4 to test capacity. Keep its setup in the repository. Add an uptime monitor. Back up the database outside Oracle before real learners |
| **Learners' personal data and safety** (Q2, Q3) | Most learners are under 18. POPIA consent, where data is stored, and safeguarding must be solved before real learners | A proof of concept without real learners (brief section 18). The free-tier data rule is enforced in the AI gateway | Answer Q2 and Q3, and check where Resend and the AI provider store data, before real learners |
| **Licensing and credit** (Q11) | CC BY requires credit and a note that the material was changed | Everything generated records its source (ADR-0003) | Show the credit wherever lessons appear |
| **Security mistakes.** Qonda's own sign-in, and hidden instructions in uploaded material (Q8) | A breach, or a tutor manipulated by a document | Identity's defaults and lockout. Material is treated as material, never as instructions. The answer isn't given to the AI until the rules allow it | Keep .NET updated, and include manipulation cases in the tutor tests |
| **One developer, learning a new stack** | C#, .NET and Blazor are new to the owner, and it's easy to stall | Small steps, a walking skeleton first, and explanations as new concepts appear | Keep milestones small, and review the roadmap as things are learned |
| **AI cost once real learners arrive** (Q10) | A model whose terms allow learners' data may cost money for every session | The gateway tracks cost | Measure token use during the proof of concept, and estimate the cost of a session |

## Roadmap

No dates: it moves at the owner's pace. Each stage ends with something that works.

1. **Finish the design.** Done on 2026-09-28: the risks and this roadmap were reviewed, and hosting was decided ([ADR-0013](decisions/0013-host-on-an-always-free-oracle-server.md)).
2. **Walking skeleton (step 4).** Sign up for Oracle and create the server, to find out early whether Johannesburg has capacity. Install .NET. Set up the repository layout. Then build the thinnest end-to-end path, *deployed*: sign in → one hand-written lesson → answer one question → a tutor reply through the AI gateway → the attempt saved. It also needs automated builds.
3. **First topic, end to end (the proof of concept).** The first topic is the heart (Life Sciences Grade 10). Build:
   - material intake for its CC BY chapter;
   - lessons built after upload, reviewed by the team;
   - a question bank with the book's answers;
   - the answer checker, with numbers checked by code and explanations by the AI;
   - the tutor's teaching rules;
   - a quiz and progress.
4. **Tutor quality.** Resume the parked step 2 conversation tests. Adjust which rules sit in code and which in instructions (ADR-0001). Measure start-up on a budget phone.
5. **Second topic.** Content only, with no new code. That proves the curriculum and content really are data (brief section 10).
6. **Ready for real learners.** Answer Q2, Q3 and Q9. Choose an AI model whose terms allow learners' data. Add email delivery reports and parental-consent emails. Estimate the cost of a session (Q10). Back up the database outside Oracle, and decide whether one server is still reliable enough ([ADR-0013](decisions/0013-host-on-an-always-free-oracle-server.md)).
7. **Later:** the items under "Room for later", plus the tutor character (Q13).

## Room for later

- **Teachers, schools and the Department of Basic Education** (brief section 12). Accounts gain roles, and material can be shared more widely: with a class, a school or everyone. The curriculum catalogue is already data.
- **An internal tool for the team.** It is used to review lessons before learners see them ([ADR-0003](decisions/0003-build-lessons-once-after-upload.md)), and later it grows into tools for teachers. Its framework is open. Its users are on desktops, so download size matters less than it does for the learner app.
- **Voice** (brief section 8). Speech in and out would be added to the learner app and the AI gateway. The persona is already separate from the teaching rules.
- **AI-written questions** (Q7). Each one needs a checked answer before a learner sees it.
- **Adaptive teaching** (brief section 5). The progress tracker already records every attempt and hint, which later adaptation can learn from.
- **Offline use and data budgets** (Q12). These are still open, and they will affect the learner app most.
