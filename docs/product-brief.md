You are designing and building an AI-powered learning platform for South African high-school learners.

The product is inspired by tools such as Turbo AI, but it should have a fundamentally different emphasis: helping learners actually understand and learn rather than simply using AI to obtain answers.

## 1. Core Problem

Many learners already use ChatGPT and other AI tools to complete homework and assignments. While this can produce an answer quickly, it can bypass the learning process.

The goal of this platform is to use AI as an adaptive tutor.

The system should guide learners through problems, explain concepts, ask questions, provide hints, test understanding, and adapt its teaching approach rather than simply completing the learner’s work for them.

The product should initially be designed for the South African high-school education environment, with the possibility of eventually being suitable for schools and large-scale deployment through the South African Department of Basic Education.

## 2. Core Learning Philosophy

The central principle is:

Don’t just give the learner the answer. Help the learner arrive at and understand the answer.

The AI should generally:

* Ask the learner what they already understand.
* Break difficult concepts into smaller pieces.
* Explain concepts in an appropriate way for the learner’s grade and ability.
* Ask guiding questions.
* Provide hints before providing solutions.
* Allow the learner to attempt problems themselves.
* Identify misconceptions.
* Explain why an answer is incorrect.
* Encourage the learner to try again.
* Gradually increase or decrease difficulty.
* Only reveal a complete solution when pedagogically appropriate.

The system should avoid becoming a homework-answering machine.

## 3. Learning Material

The platform should allow learning material to become the context for the AI tutor.

Potential sources include:

* PDFs
* textbooks
* class notes
* worksheets
* assignments
* study guides
* presentations
* videos
* audio recordings
* websites
* teacher-provided material
* other educational resources

The system should process this material and make it available as contextual knowledge for the learner’s learning experience.

The AI should be able to understand the relationship between:

Learning material → lesson/concept → assignment/homework → learner’s attempt → tutoring interaction

For example, if a learner uploads a mathematics assignment and the relevant textbook chapter, the AI should understand that the assignment is based on that material and tutor the learner using the appropriate concepts.

## 4. Homework and Assignment Tutor

A major feature should be an assignment-aware AI tutor.

Instead of:

Learner: “What’s the answer to question 4?”

AI: “The answer is 27.”

The system should behave more like:

AI: “Before we solve it, what information do you think the question is giving us?”

Then progressively guide the learner.

The tutor may provide:

1. A question prompting the learner to think.
2. A small hint.
3. A more explicit hint.
4. An explanation of the relevant concept.
5. A worked example of a similar problem.
6. A step-by-step solution if appropriate.

The learner should have opportunities to attempt the problem before the system reveals the solution.

## 5. Adaptive Teaching

The platform should support different learner personalities, preferences, abilities and learning behaviours.

The tutor should be able to adapt things such as:

* Explanation complexity
* Amount of detail
* Pace
* Question frequency
* Use of examples
* Visual explanations
* Analogies
* Practice difficulty
* Encouragement
* Amount of scaffolding

The system should learn from the learner’s interactions rather than permanently assigning them a simplistic personality label.

For example, if a learner repeatedly demonstrates that they understand concepts but struggle with applying them, the tutor should adjust its teaching accordingly.

## 6. Bite-Sized Lessons

The platform should be capable of converting larger learning material into smaller learning units.

A topic could be broken into:

* Concept
* Short explanation
* Example
* Interactive question
* Learner attempt
* Feedback
* Short practice exercise
* Knowledge check

The learner should be able to progress through material in manageable sections rather than consuming an entire textbook or lecture at once.

## 7. Quizzes and Knowledge Checks

The platform should generate quizzes based on the learner’s actual learning material.

Quiz types could include:

* Multiple choice
* True/false
* Short answer
* Numerical problems
* Conceptual questions
* Scenario-based questions
* Step-by-step problems

The system should use quiz results to identify knowledge gaps.

Quizzes should not simply test whether the learner memorised an answer. Where appropriate, questions should test whether they understand the underlying concept.

## 8. Conversational / Voice Tutoring

The system should optionally be able to talk the learner through difficult concepts or problems.

For example:

* Explain a difficult concept conversationally.
* Walk through a problem step-by-step.
* Ask the learner questions verbally.
* Let the learner explain their reasoning.
* Respond to misconceptions.
* Provide encouragement and clarification.

The learner should be able to choose between traditional text interaction and conversational/voice-based learning where technically feasible.

## 9. Learner Progress

The system should eventually maintain a learner’s learning context.

Potential information includes:

* Subjects
* Grade
* Topics studied
* Topics mastered
* Topics requiring reinforcement
* Quiz performance
* Common mistakes
* Difficulty level
* Progress through lessons
* Assignment history
* Learning preferences

This information should be used to improve future tutoring interactions.

The system should distinguish between temporary conversation context and persistent learner knowledge/progress.

## 10. South African Education Context

The initial product should be designed with South African high-school learners in mind.

The architecture should therefore allow the system to incorporate:

* Grade
* Subject
* Curriculum
* CAPS-aligned material where applicable
* South African terminology
* Local educational resources
* Teacher-provided curriculum material
* School-specific material

Do not hard-code assumptions about the curriculum into the architecture. The curriculum and educational content should be represented as configurable data so that the platform can evolve.

## 11. Potential User Experience

A learner could potentially enter the platform and select:

Grade → Subject → Topic

They could then:

* Learn a concept.
* Upload or open relevant material.
* Complete a bite-sized lesson.
* Take a quiz.
* Start homework.
* Ask the AI tutor for help.
* Attempt problems.
* Receive hints.
* Review mistakes.
* Continue practising weak areas.

The system should make the learning journey feel continuous rather than treating every interaction as an isolated ChatGPT conversation.

## 12. Product Direction

The product should eventually be capable of supporting multiple users and roles, potentially including:

### Learners

Access lessons, assignments, quizzes, tutoring and progress.

### Teachers

Potentially upload learning material, create assignments, monitor learner progress and review areas where learners struggle.

### Schools

Potentially manage learners, teachers, subjects, curriculum material and school-specific content.

### Education Department

Potentially support large-scale deployment and curriculum-aligned educational programmes.

These institutional capabilities do not all need to be implemented in the first version. The architecture should leave room for them.

## 13. MVP Principle

Do not attempt to build the entire platform at once.

First establish a small but functional learning loop:

Learning material → AI understands material → learner receives lesson → learner attempts questions → AI tutors learner → quiz → progress

The MVP should prove that this learning loop works effectively before adding extensive institutional functionality.

## 14. Important Engineering Principle

The AI should not be treated as the entire application.

Design the system as a proper software product with clear separation between:

* Frontend
* Backend
* Authentication
* User/learner profiles
* Educational content
* Document ingestion
* Content processing
* AI/LLM services
* Retrieval/context
* Tutoring logic
* Quiz generation
* Progress tracking
* Database
* Storage
* Observability
* Security

Use appropriate architecture and technology based on the actual requirements rather than blindly choosing technologies because they are popular.

## 15. AI Tutor Behaviour

The tutor should have explicit rules governing how it behaves.

The system should prioritise:

Understanding > completion

Guidance > direct answers

Reasoning > memorisation

Attempt > solution

Feedback > judgement

The tutor should be encouraging but should not simply praise every response.

It should accurately identify incorrect reasoning and explain what needs to change.

It should also recognise when directly providing an answer is appropriate, such as after sufficient attempts, when explaining a completed solution, or when the learner explicitly asks for an explanation after trying.

## 16. Future Vision

The long-term vision is an AI-powered educational platform designed specifically around the needs of South African learners.

It should combine capabilities similar to modern AI learning platforms — document understanding, summaries, quizzes, flashcards, bite-sized lessons and conversational AI — with a stronger emphasis on active learning and personalised tutoring.

The ultimate objective is not to make students better at asking AI for answers.

It is to make AI better at teaching students how to think and solve problems themselves.

## 17. Development Instructions

Before implementing anything:

1. Analyse these requirements.
2. Identify ambiguities and missing requirements.
3. Propose an initial architecture.
4. Explain the major components and how they interact.
5. Identify the smallest sensible MVP.
6. Identify technical risks and important trade-offs.
7. Propose a development roadmap.

Do not immediately generate a massive codebase.

The system should be designed incrementally, with each major component being understandable, testable and replaceable.

Where requirements are ambiguous, explicitly state the assumption rather than silently inventing requirements.

The architecture should be designed so that the AI/LLM provider can potentially be changed later without rewriting the entire application.

## 18. MVP Scope

These decisions narrow the first version. They resolve Q1, Q4 and Q6 and narrow Q7 in the [open questions](open-questions.md).

### Primary user

The MVP is for an individual learner, who can upload learning material on demand. Because learners upload their own material, turning uploaded material into lessons is part of the MVP.

For the MVP, the project team will upload the test material through that same feature.

### Out of scope for the MVP

* Teacher features, such as a teacher making material available to their learners.
* Material supplied by institutions, such as schools or the Department of Basic Education.

The architecture should still leave room for both, as described in section 12.

### Content

Two topics, chosen for breadth. Vertical projectile motion is mostly calculations, while the heart leans on written explanations and diagrams. Together they cover both ways of checking answers (see Q7).

* **Life Sciences, Grade 10: the heart.**
  * CAPS: Term 3, "Transport systems in mammals (Human)".
  * Source: chapter 7, "Transport systems in animals", of [Siyavula's Grade 10 Life Sciences textbook](https://www.siyavula.com/read/za/life-sciences/grade-10).
* **Physical Sciences, Grade 12: vertical projectile motion.**
  * CAPS: Term 1, "Vertical projectile motion in one dimension (1D)".
  * Source: chapter 3 of [Siyavula's Grade 12 Physical Sciences textbook](https://www.siyavula.com/read/za/physical-sciences/grade-12/vertical-projectile-motion-in-one-dimension).

The content must come from the CC BY versions of these books, not from Siyavula's branded PDFs (see Q11).

The topics are built one after the other:

* The heart is built first. The owner chose it on 2026-09-28 because it is the easier topic.
* Adding the second topic should need only new content, not new code.
* If more people join the team, both topics can be built at the same time.

### Proof of concept first

The first deployable version is a proof of concept, used by the owner and the team without real learners. Real learners come once it gains momentum, and the design adapts as needed then. It is still built properly: being a proof of concept is no excuse for poor-quality work.

### Questions and answers

The MVP only uses questions whose answers are given in the book or its teacher's guide. The book is the source of truth for what counts as correct. Questions without an answer in the book, which a teacher would otherwise mark, are left out for now. Talking to teachers about how they mark such work comes later.

### Platform

Mobile-first. Other platforms will be supported later.
