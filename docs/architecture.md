# Architecture

How Qonda is put together: the main building blocks, what each one is responsible for, and how the MVP loop moves through them. This file describes the current design. The reasoning behind significant decisions is recorded in the [ADRs](decisions/README.md).

**Status:** first draft, 2026-09-28, waiting for the owner's review. It is deliberately technology-neutral: no language, framework, database or AI provider is chosen here, because each of those gets its own ADR. Risks and a roadmap will be added later in [step 3](next-steps.md#the-plan).

## Design principles

These come from the [product brief](product-brief.md) and the decisions made so far.

- **The AI is one part of the system, not the whole of it** (brief section 14). Anything that doesn't need AI, such as who a learner is and what they have covered, is handled without it.
- **The learning material is the source of truth.** The tutor teaches from the learner's material and checks answers against the book's answers ([brief section 18](product-brief.md#18-mvp-scope), Q7).
- **Teaching rules and persona are separate.** The rules decide what the tutor does next. The persona only decides how it sounds (Q13).
- **Curriculum and content are data, not code** (brief section 10). Adding the second MVP topic should need new content only.
- **The AI provider can be swapped** (brief section 17). During development the models run on free tiers, so no real learner's data may reach them (Q2).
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
| Lessons and questions | Turns sections into bite-sized lessons (brief section 6) and keeps a bank of questions with the book's answers (brief section 18). Builds quizzes from the bank. Every lesson and question records the passage it came from (Q11). | Educational content, quiz generation |
| Tutor | Runs the conversation while a learner works on a question. Its **teaching rules** decide the next move: a question, a hint, a bigger hint, an explanation or the solution (brief sections 4 and 15, Q8). Its **persona** decides only how that move sounds (Q13). It uses the relevant passage of the material, so it stays consistent with the book. | Tutoring logic, retrieval |
| Answer checker | Decides whether a learner's answer is right by comparing it with the book's answer (Q7). For a number with a unit, the AI can read the learner's answer and code compares it. For a written explanation, the AI judges it against the book's answer. It is kept separate from the tutor so it can be tested on its own. | Tutoring logic |
| Progress tracker | Records every attempt, hint and quiz result, and works out what the learner knows and what needs more work (brief section 9). | Progress tracking |
| AI gateway | The only block that talks to AI providers. The other blocks ask it for AI work through one interface of our own, so the provider can be swapped (brief section 17). It also handles keys, request limits and cost, and stops real learners' data from reaching a free tier. | AI/LLM services |
| Database and file storage | The database holds the records listed under "Main records". File storage holds uploaded originals and images. | Database, storage |
| Security, privacy and observability | Apply across every block. They cover sign-in and permissions, consent and data rules (Q2), and safeguarding (Q3). They also cover treating uploaded text as material, never as instructions (Q8). For observability: logs, error tracking and AI cost. | Security, observability |

## How the MVP loop moves through the blocks

This follows the loop in brief section 13.

1. **Material is uploaded.** For the MVP, the team uploads a CC BY chapter through the learner app. Material intake keeps the original in file storage, records its source and licence, and links it to a topic in the curriculum catalogue.
2. **The AI understands the material.** Material intake extracts the text and images, splits them into sections, and finds the exercises and their answers. Where it needs AI, for example to work out which concept a section teaches, it goes through the AI gateway.
3. **The learner receives a lesson.** Lessons and questions turns the sections into short lessons, each crediting the passage it came from.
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

## Choices for the owner

This draft leaves three design choices open. Whichever way they go, the building blocks stay the same.

### 1. One application, or separate services?

- **One application with separate modules.** The building blocks are separate parts of one backend program. There is one thing to build, test and deploy, but keeping the blocks within their boundaries takes discipline.
- **Separate services.** Each block, or group of blocks, runs as its own program and talks to the others over the network. Each can use a different language and be scaled on its own, but there is much more to build, deploy and monitor.

### 2. When are lessons and questions generated?

- **Once, after the material is uploaded, then stored.** They can be reviewed before learners see them. The AI cost is paid once, and every learner sees the same lesson.
- **Live, during each learner's session.** They can adapt to the learner. But the AI cost is paid every session, they can't be reviewed first, and two learners may see different lessons.
- **A mix.** Lessons are stored after upload, and the live tutoring adapts around them.

### 3. How are the teaching rules enforced?

- **By code.** For example, the AI isn't given the final answer until the rules allow revealing it, so it can't give away what it doesn't have. This is reliable and testable, but less flexible, and hints may be weaker when the AI doesn't know where the learner should end up.
- **By instructions to the AI.** The rules are written into the tutor's instructions. This is flexible, but the AI can break the rules, as in the "bananas" clip.
- **A mix of both.**

The parked step 2 test would show how far instructions alone can be trusted.

## Room for later

- **Teachers, schools and the Department of Basic Education** (brief section 12). Accounts gain roles, and material can be shared more widely: with a class, a school or everyone. The curriculum catalogue is already data.
- **Voice** (brief section 8). Speech in and out would be added to the learner app and the AI gateway. The persona is already separate from the teaching rules.
- **AI-written questions** (Q7). Each one needs a checked answer before a learner sees it.
- **Adaptive teaching** (brief section 5). The progress tracker already records every attempt and hint, which later adaptation can learn from.
- **Offline use and data budgets** (Q12). These are still open, and they will affect the learner app most.
