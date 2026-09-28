# ADR-0010: Reach AI providers through Qonda's own AI operations, built on Microsoft.Extensions.AI

- **Status:** Accepted
- **Date:** 2026-09-28
- **Deciders:** the owner, following the assistant's recommendation on request
- **Related:** Q2, Q7, Q8; brief section 17 (swappable provider); [ADR-0001](0001-enforce-teaching-rules-with-code-and-instructions.md) (teaching rules), [ADR-0002](0002-use-csharp-and-dotnet-for-the-backend.md) (C# and .NET); the AI gateway in [the architecture](../architecture.md)

## Context

The AI gateway is the only building block that talks to AI providers. It has four jobs:

- letting the provider be swapped without rewriting the application (brief section 17);
- enforcing the rule that no real learner's data goes to a free tier that trains on its inputs (Q2);
- tracking cost;
- giving ADR-0001's code-enforced teaching rules a clear boundary.

During development the model is Gemini on its free tier. Before real learners use the tutor, the gateway will need a model whose terms allow their data. The tutor's replies should appear as they are written, which means streaming.

On 2026-09-28 it was checked that Google's official .NET library for Gemini implements Microsoft.Extensions.AI's `IChatClient` interface.

## Options considered

### Option 1: Qonda's own small interface only

One adapter per provider, each using that provider's official library.

- Pros: exactly what Qonda needs, with no extra layer.
- Cons: rebuilds provider switching, logging and retries that a standard already offers.

### Option 2: Microsoft.Extensions.AI (`IChatClient`) directly

- Pros:
  - The standard .NET interface.
  - Swapping providers is usually a one-line change in setup.
  - Add-on layers for logging, caching, retries and telemetry.
  - Streaming.
- Cons: the rest of the backend would talk in general chat terms, so Qonda's rules would have no single place to live.

### Option 3: An AI framework, such as Semantic Kernel

- Pros: a lot built in, including prompts, agents, plugins and memory.
- Cons: a lot of "magic", and much of it overlaps with rules Qonda keeps in its own code (ADR-0001).

### Option 4: Direct web requests to each provider

- Pros: nothing hidden.
- Cons: the most code to write and maintain, for no benefit while official libraries exist.

### Option 5: A mix of options 1 and 2

The gateway offers a few Qonda-specific operations, built on `IChatClient`. Examples: "the tutor's next reply", "judge a written explanation" and "build a lesson from these sections".

## Decision

Option 5. The rest of the backend uses only Qonda's AI operations. The gateway implements them on top of `IChatClient`, with Google's Gemini library behind it for now.

## Consequences

- **Swapping providers.** Moving to another provider or model, for example when real learners arrive, is a change to the gateway's setup. The tutor, the answer checker and the lesson builder don't change.
- **One place for the free-tier data rule.** The gateway knows whether the current provider is a free tier that trains on its inputs, and refuses to send real learners' data to it.
- **Testing without calling the AI.** Tests can replace Qonda's AI operations with a fake that returns fixed replies, so they are free, fast and repeatable. Checking how well a real model tutors is separate work: the conversation tests described for the parked step 2.
- **Keeping the operations Qonda-shaped.** The operations should stay few, and provider details must not leak through them.
- **Provider-specific features.** A provider's own features are used through its library, inside the gateway only.
- **Room to grow.** Microsoft's newer agent tooling builds on the same interface, so it stays an option if Qonda ever needs it.
