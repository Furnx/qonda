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

### Q6. What is the MVP slice?

Which single grade, subject and topic should the first version cover?

**Why it matters:** a maths tutor needs equation rendering and answer checking; a history tutor needs essay feedback. They are very different builds.

**Progress:** narrowed to one topic, from one book, for one grade, with a shortlist of Life Sciences Grade 10 (the heart) or Physical Sciences Grade 12 (vertical projectile motion). See [section 18 of the brief](product-brief.md#18-mvp-scope). Still to decide: which of the two, and which book.

### Q7. How is the tutor's correctness ensured?

How do we know the tutor's own working is right, and that it is right when it tells a learner their answer is wrong?

**Why it matters:** a tutor that marks a correct answer as wrong damages both learning and trust. Options include checking answers with code (for example, a computer algebra system) rather than relying only on the LLM's judgement.

### Q8. When may the tutor reveal an answer?

How many attempts count as "sufficient"? Can a teacher configure it? How does the rule hold up when a learner insists "just tell me", or when an uploaded document contains hidden instructions aimed at the AI (prompt injection)?

**Why it matters:** this rule is the core of the product's learning philosophy, so it needs to be explicit, testable and hard to bypass.

### Q9. How will we know the learning loop "works effectively"?

The brief's MVP principle requires proving this. What is measured: quiz improvement, attempts made before asking for hints, whether learners come back?

**Why it matters:** without a definition, the MVP cannot clearly succeed or fail, and the data needed to measure it must be collected from the start.

### Q10. Who pays, and how much may a tutoring session cost?

Learners, parents, schools or the Department of Basic Education?

**Why it matters:** at the scale of millions of learners, the cost of each session drives model choice, caching and the architecture.

### Q11. What learning material may the platform store and process?

Can it keep copies of copyrighted textbooks that learners upload? Could openly licensed South African material, such as Siyavula's textbooks, supply the MVP's content if the licence terms allow?

**Why it matters:** this affects storage, whether material can be shared between learners, and where the MVP's starter content comes from.

### Q12. What data budget and offline support must the mobile experience meet?

Split out from Q4. How much mobile data may a typical session use, including uploading material? Must any of it work offline, or with an unreliable connection?

**Why it matters:** mobile data is expensive for many South African learners. These limits shape how uploads, lessons and voice features reach the phone.

## Resolved

### Q1. Who is the first user, and who supplies the learning material?

**Answer:** an individual learner, who uploads learning material on demand. For the MVP, the project team uploads the test material through the same feature. Teacher features and institution-supplied material come later. Recorded in [section 18 of the brief](product-brief.md#18-mvp-scope).

### Q4. Which devices, data budgets and connectivity must be supported?

**Answer:** mobile-first, with other platforms later. The data-budget and connectivity parts moved to Q12. Recorded in [section 18 of the brief](product-brief.md#18-mvp-scope).
