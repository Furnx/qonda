# Next steps

Where the project stands and what comes next. Start here when picking the work back up, whether you are the owner, a collaborator or an AI assistant. Keep this file current as work happens; [CLAUDE.md](../CLAUDE.md) tells AI assistants when to update it.

Last updated: 2026-09-28, during the second session.

## Where things stand

- The repository foundation is in place: [README](../README.md), [product brief](product-brief.md), [open questions](open-questions.md), and the [ADR guide and template](decisions/README.md).
- The GitHub remote is the private repository `Furnx/qonda`, connected as `origin` over SSH.
- No technology stack has been chosen and there is no application code yet.
- Run `git status` and `git log` to see what has been committed and pushed.

## Decisions so far

- **Name:** Qonda (a working name). It means "understand" in isiZulu and isiXhosa.
- **MVP scope** ([brief section 18](product-brief.md#18-mvp-scope)):
  - The primary user is an individual learner who uploads learning material on demand, so turning uploaded material into lessons is part of the MVP.
  - The team uploads the MVP's test material through that same feature.
  - Teacher features and material from schools or the Department of Basic Education are out of scope for now. The design must still leave room for them.
  - The platform is mobile-first, with other platforms later.
  - Content is one topic, from one book, for one grade. There are two candidates, listed under "Waiting on the owner".
  - Questions are limited to those with answers in the book or its teacher's guide. The book is the source of truth for what is correct.
- **Open questions:** Q1 and Q4 are resolved, Q6 and Q7 are narrowed, Q11 has progress on the MVP book's licence, and Q12 was split out from Q4. Q13 (a tutor character or mascot) was added; the owner is leaning towards a funny, quirky character.

## The plan

Each step feeds the next.

1. **Answer the questions that shape the architecture: Q1, Q4 and Q6.** ← *current step*. Q1 and Q4 are done. Q6 still needs the final topic and book.
2. **Test the riskiest assumption** with a throwaway script, with no frontend and no database. The language and LLM provider used here are not binding decisions and do not get ADRs.
3. **Architecture**, following section 17 of the brief: components and how they interact, the MVP loop, risks and a roadmap. The output is `docs/architecture.md` describing the current design, plus an ADR for each technology decision. Points raised for this step:
   - Q13 stays open only if the tutor's persona (name, personality, voice) is kept separate from its teaching rules.
   - Lessons and quiz questions generated from CC BY material must credit the source and say that it was changed (see Q11). Generated content therefore has to keep track of the material it came from.
4. **Walking skeleton:** the thinnest version of the MVP loop that runs end to end. For example, one lesson → the learner answers → the tutor responds → the result is saved. Every layer exists but does almost nothing.

## Waiting on the owner

Let the owner answer these before offering answers.

1. **Pick the MVP topic and book** from the shortlist. Both topics are covered by a Siyavula textbook. Licensing does not rule out either one, as long as the content comes from a CC BY copy rather than Siyavula's branded PDF (see Q11). Details checked on 2026-09-28:
   - **Life Sciences, Grade 10: the heart.**
     - CAPS: Grade 10, Term 3, "Transport systems in mammals (Human)".
     - Siyavula: chapter 7, "Transport systems in animals", of the [Grade 10 Life Sciences book online](https://www.siyavula.com/read/za/life-sciences/grade-10) (CC BY 3.0).
     - The website is the only working CC BY copy, because the CC BY ePub download is broken.
   - **Physical Sciences, Grade 12: vertical projectile motion.**
     - CAPS: Grade 12, Term 1, "Vertical projectile motion in one dimension (1D)".
     - Siyavula: chapter 3 of the Grade 12 Physical Sciences book, [online](https://www.siyavula.com/read/za/physical-sciences/grade-12/vertical-projectile-motion-in-one-dimension) (CC BY 3.0) or as the unbranded ePub (CC BY).

   Criteria discussed:
   - whether a learner's answers can be checked automatically (see Q7)
     - Both topics mix question types. Vertical projectile motion is mostly calculations, which code can check. The heart leans on written explanations and diagrams, which the AI has to judge against the book's answer.
   - choosing a topic the owner knows well enough to judge the tutor's teaching
   - an openly licensed book (see Q11)
   - being able to reach real learners in that grade for testing

   Once the book is chosen, check that its exercise answers can be used. Siyavula lists a teacher's guide for each book, but their licences have not been checked yet.
2. **Thinking question (feeds step 2):** which part of the MVP loop is technically riskiest, and why?
3. **Optional understanding check** from the repository setup:
   - If both `apps/api/.env` and `apps/api/.env.example` are added, which one does git track, and which lines of `.gitignore` decide that?
   - If `.gitattributes` were deleted, where would things break first, and why?
   - If an accepted ADR's decision is later reversed, what happens in `docs/decisions/`, and what must not be done to the old ADR?

## Decisions ahead (not yet made)

These are recorded so the constraints are clear. No recommendation has been made; the owner makes these decisions, and each one gets an ADR.

| Decision | Constraint |
|---|---|
| Web UI | Browsers require TypeScript/JavaScript; the framework is open. Mobile-first narrows it to a responsive web app, an installable web app (PWA) or a native app. |
| Document processing and answer checking | Loosely constrained. Hosted APIs work from any language, but Python has the strongest libraries (PDF/OCR parsing, SymPy for checking algebra). |
| Backend API | Open: Python, TypeScript, Java, C# or Go. |
| Database | Open, but the data is strongly relational (grade → subject → topic → attempt). |
| LLM access | A thin interface of our own over provider SDKs, or a library. This is where the brief's "swappable provider" requirement lives. |
| Repository shape | One repository for all components (monorepo), or one per component. |

## Working agreements

- **The owner commits and pushes.** Assistants prepare changes, but do not commit or push.
- **Sections 1–17 of the brief are the owner's original text** with only headings added. Record new decisions as new sections, or in ADRs, rather than rewriting them.
- **Question IDs are permanent.** Resolved questions move to the Resolved section with a link to where the answer is recorded.

## Environment notes

These notes are for the owner's development machine.

- **Installed:** git 2.34, GitHub CLI, Node 22, Python 3.13 (`python`), Java 25 and Docker. .NET is not installed.
- **Python launcher:** `py` launches Python 3.11, not 3.13. Use `python`, or give `py` an explicit version (`py -3.13`).
- **OneDrive:** the repository lives in a OneDrive-synced folder. Once `node_modules` or `.venv` exist, syncing can become slow and cause git "permission denied" errors. Moving the repository outside OneDrive is the usual fix.
- **GitHub CLI:** `gh auth status` can time out reading the system keyring. Other `gh` commands still work.
