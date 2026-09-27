# ADR-0001: Enforce the tutor's teaching rules with both code and instructions

- **Status:** Accepted
- **Date:** 2026-09-28
- **Deciders:** the owner
- **Related:** Q7, Q8, Q13; the tutor in [the architecture](../architecture.md)

## Context

The tutor must guide learners towards answers rather than hand them over (brief sections 2, 4 and 15). Its teaching rules decide the next move: a question, a hint, a bigger hint, an explanation or the solution. The rules need to be hard to bypass, including when a learner insists "just tell me" or an uploaded document contains hidden instructions aimed at the AI (Q8).

AI models are trained to be helpful, which can mean giving the answer away. A Turbo AI clip the owner shared shows exactly that: the AI gave the full answer after one wrong attempt. The step 2 test, which would measure how reliably a model follows instructions, is parked, so the design has to allow for the rules being broken.

## Options considered

### Option 1: Enforce the rules in code

Code decides what the AI is allowed to do. For example, the AI is not given the final answer until the rules allow revealing it, so it cannot give away what it doesn't have.

- Pros: reliable. Can be checked with ordinary automated tests. Hard to bypass.
- Cons: less flexible. Hints may be weaker when the AI doesn't know where the learner should end up.

### Option 2: Enforce the rules through instructions to the AI

The rules are written into the tutor's instructions, and the AI follows them.

- Pros: flexible, easy to change, and able to adapt to each conversation.
- Cons: the AI can break the rules. How often it does can be measured, but not guaranteed.

### Option 3: A mix of both

Some rules are enforced in code and the rest through instructions.

- Pros: code can guard the rules that matter most, while the AI handles the judgement calls.
- Cons: there are two places to look when the tutor misbehaves, and the split has to be designed and kept clear.

## Decision

Option 3, a mix of both, on one condition set by the owner: the uploaded material stays the single source of truth. Correct answers, facts and methods come from the material, not from the AI's own knowledge, whichever way a rule is enforced.

Which rules are enforced in code is not decided yet. That will be settled when the tutor is designed in detail, and the parked step 2 test would inform it.

## Consequences

- The tutor needs a written list of its teaching rules, each marked as enforced in code or through instructions.
- Rules enforced in code can be checked with ordinary automated tests. Rules enforced through instructions need conversation tests like those described for the parked step 2.
- The tutor always works from the relevant passage of the material. Where the AI's general knowledge differs from the book, the book wins. For example, if the book says "bicuspid valve", the tutor doesn't switch to "mitral valve".
- Revisit this if testing shows the AI breaking instruction-based rules too often. The fix would be to move more rules into code.
