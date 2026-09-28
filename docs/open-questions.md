# Open questions

Ambiguities and missing requirements in the [product brief](product-brief.md). Each one needs an answer before, or while, the parts of the system it affects are designed.

Question IDs are permanent, so ADRs and discussions can refer to them (for example, "resolves Q4"). When a question is answered, record the answer where it belongs: in the brief for product requirements, or in an [ADR](decisions/README.md) for technical decisions. Then move the question to [Resolved](#resolved) with a link to that record.

## Open

### Q2. How is learners' personal information handled under POPIA?

Most high-school learners are under 18. POPIA sets specific conditions for processing children's personal information, which generally require consent from a parent or guardian. It also restricts sending personal information outside South Africa, which happens whenever a learner's data is sent to an AI service hosted overseas.

**Why it matters:** consent, where data is stored, how long it is kept and which AI providers can be used all depend on the answer. These are much harder to retrofit than to design in.

### Q3. What should the tutor do if a learner raises a safeguarding concern?

For example, a learner mentions abuse, self-harm or bullying during a conversation.

**Why it matters:** any conversational product used by minors needs a defined and tested response, possibly including a way to involve a responsible adult.

### Q5. Which languages must the tutor use?

English and Afrikaans only, or explanations in other official languages as well?

**Why it matters:** LLM quality varies a lot across South African languages, especially for speech. This affects provider choice, cost and how tutoring quality is tested.

### Q7. How is the tutor's correctness ensured?

How do we know the tutor's own working is right, and that it is right when it tells a learner their answer is wrong?

**Why it matters:** a tutor that marks a correct answer as wrong damages both learning and trust. Options include checking answers with code (for example, a computer algebra system) rather than relying only on the LLM's judgement.

**Progress:** for the MVP, correct answers come from the book or its teacher's guide ([brief section 18](product-brief.md#18-mvp-scope)). That settles where the right answer comes from, but not how a learner's answer is compared with it:

- A number with a unit, such as a calculated height, can be compared by code, allowing for different formats, units and rounding. Code can often work out the answer itself as well.
- A written explanation has to be judged by the AI against the book's answer. Having that answer makes the judgement more reliable, but it can still be wrong.

Still open: how the tutor's own working and explanations are checked.

### Q8. When may the tutor reveal an answer?

How many attempts count as "sufficient"? Can a teacher configure it? How does the rule hold up when a learner insists "just tell me", or when an uploaded document contains hidden instructions aimed at the AI (prompt injection)?

**Why it matters:** this rule is the core of the product's learning philosophy, so it needs to be explicit, testable and hard to bypass.

**Progress:** [ADR-0001](decisions/0001-enforce-teaching-rules-with-code-and-instructions.md) decides that the tutor's rules are enforced by a mix of code and instructions to the AI, with the uploaded material as the single source of truth. Still open: how many attempts count as sufficient, whether a teacher can configure it, and which rules are enforced in code.

### Q9. How will we know the learning loop "works effectively"?

The brief's MVP principle requires proving this. What is measured: quiz improvement, attempts made before asking for hints, whether learners come back?

**Why it matters:** without a definition, the MVP cannot clearly succeed or fail, and the data needed to measure it must be collected from the start.

### Q10. Who pays, and how much may a tutoring session cost?

Learners, parents, schools or the Department of Basic Education?

**Why it matters:** at the scale of millions of learners, the cost of each session drives model choice, caching and the architecture.

### Q11. What learning material may the platform store and process?

Can it keep copies of copyrighted textbooks that learners upload? Could openly licensed South African material, such as Siyavula's textbooks, supply the MVP's content if the licence terms allow?

**Why it matters:** this affects storage, whether material can be shared between learners, and where the MVP's starter content comes from.

**Progress:** checked on 2026-09-28 for the MVP's content. Siyavula's textbooks cover both MVP topics. Whether their content can be used depends on which copy it comes from:

- Siyavula's branded PDFs and ePubs are CC BY-ND. They may be copied and shared, but "you cannot adapt or change these versions". Lessons generated from them would probably count as adaptations.
- The same content is also released under CC BY on [Siyavula's website](https://www.siyavula.com/read) (CC BY 3.0) and as unbranded ePubs. Siyavula says these may be adapted "in any way, with the only requirement being to give appropriate credit to Siyavula". The CC BY licence also requires saying that the material was changed.
- The DBE's *Mind the Gap* study guides are CC BY-NC-SA 3.0. They may not be used commercially, and anything made from them must be released under the same licence.
- Images and videos embedded from other sources may carry their own licences.

Still open: material that learners upload that is not openly licensed, such as copyrighted textbooks. For CC BY material it doesn't matter whether AI-generated lessons legally count as adaptations, because CC BY allows adaptation either way. For any other material it does matter, and a lawyer's view would be needed.

### Q12. What data budget and offline support must the mobile experience meet?

Split out from Q4. How much mobile data may a typical session use, including uploading material? Must any of it work offline, or with an unreliable connection?

**Why it matters:** mobile data is expensive for many South African learners. These limits shape how uploads, lessons and voice features reach the phone.

**Progress:** the owner's judgement, from knowing South African high-school learners (2026-09-28): a one-off download of 1–3 MB, such as a Blazor WebAssembly app's first load, is negligible for them. The data used by every lesson and tutor reply still matters. Learners use all kinds of phones, from entry-level to high-end. The owner judges that a few seconds of start-up time on a slower phone is acceptable. Still open: a measured target, sometimes called a performance budget, such as how many seconds until a learner can interact on a budget phone.

### Q13. Should the tutor have a character, such as a mascot with a voice and a personality?

Raised by the owner, inspired by an AI mascot in Turbo AI. **Current leaning:** yes, a funny, quirky character that a learner can talk to. It is not yet part of the MVP scope in [section 18 of the brief](product-brief.md#18-mvp-scope).

Still to decide: whether it belongs in the MVP or comes later; its name, personality and look; how its humour adapts when a learner is frustrated; how it stays a tutor rather than a companion (see Q3); its voice, language and accent (see Q5); and its data and cost impact (see Q10 and Q12).

**Why it matters:** a character can keep learners going when they are stuck, but its persona has to sit underneath the teaching rules. A character that "just wants to help" is the one most likely to hand over answers. Keeping the persona separate from the teaching rules keeps this option open, whatever is decided.

## Resolved

### Q1. Who is the first user, and who supplies the learning material?

**Answer:** an individual learner, who uploads learning material on demand. For the MVP, the project team uploads the test material through the same feature. Teacher features and institution-supplied material come later. Recorded in [section 18 of the brief](product-brief.md#18-mvp-scope).

### Q4. Which devices, data budgets and connectivity must be supported?

**Answer:** mobile-first, with other platforms later. The data-budget and connectivity parts moved to Q12. Recorded in [section 18 of the brief](product-brief.md#18-mvp-scope).

### Q6. What is the MVP slice?

**Answer:** two topics, built one after the other: Life Sciences Grade 10 (the heart) and Physical Sciences Grade 12 (vertical projectile motion). Both come from Siyavula's openly licensed textbooks. The question asked for a single topic, but the owner chose both for breadth: one topic is mostly calculations and the other is mostly written explanations. Recorded in [section 18 of the brief](product-brief.md#18-mvp-scope).
