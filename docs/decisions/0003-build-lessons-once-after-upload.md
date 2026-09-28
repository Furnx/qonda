# ADR-0003: Build lessons once after upload and keep them

- **Status:** Accepted
- **Date:** 2026-09-28
- **Deciders:** the owner
- **Related:** Q2, Q7, Q11; "Lessons and questions" in [the architecture](../architecture.md)

## Context

Lessons are generated straight from the uploaded material (brief sections 3 and 6). The question was *when*: once, after the material is uploaded, or each time a learner opens a lesson.

These forces apply:

- **Free-tier AI.** During development the AI models run on a free tier, which limits how many requests can be sent.
- **Learners' data.** No real learner's data may go to a free tier that trains on its inputs (Q2).
- **Attribution.** Generated content must credit the passage it came from (Q11).
- **Reliability.** A lesson that can be checked before learners see it is less likely to teach something wrong (Q7).

## Options considered

### Option 1: Build once after upload, then keep

- Pros:
  - One AI request per lesson, ever.
  - Only book content goes to the AI.
  - Lessons can be reviewed before learners see them.
  - Every learner sees the same lesson.
  - Attribution is recorded once.
- Cons:
  - Lesson text can't adapt to each learner.
  - Lessons must be rebuilt when the material, or the instructions for building lessons, change.

### Option 2: Build fresh each time a learner opens a lesson

- Pros: the lesson can adapt to the learner.
- Cons:
  - An AI request every time any learner opens any lesson, which quickly runs into free-tier limits.
  - Adapting to the learner sends learner data to the AI.
  - Lessons can't be reviewed first, and two learners may see different lessons.

### Option 3: A mix

Lessons are stored after upload, and the live tutoring adapts around them.

- Pros: stored lessons, with adaptation in the conversation.
- Cons: two ways of producing teaching content to design and keep consistent.

## Decision

Option 1. Lessons are built once, after the material is uploaded, and stored. The question bank, which comes from the book's exercises and answers, is built at the same time.

## Consequences

- **Lessons are built in the background.** Building them takes minutes, so it happens after the upload without the learner waiting.
- **Lessons can be reviewed.** For the MVP, the team can check lessons before test learners see them.
- **Adaptation moves into the tutoring.** Every learner sees the same lesson for the same material. So the adaptation in brief section 5, such as explanation complexity and pace, happens in the tutoring and in choosing what comes next, not in the stored lesson text.
- **Lessons record where they came from.** Each stored lesson records which material, and which version of the lesson-building instructions, produced it. That way, lessons that need rebuilding can be found.
- Revisit this if learners need lesson text that changes for each of them.
