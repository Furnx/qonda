# Qonda

An AI-powered learning platform for South African high-school learners, built around one principle from the [product brief](docs/product-brief.md):

> Don't just give the learner the answer. Help the learner arrive at and understand the answer.

Many learners already use AI chatbots to complete homework, which can skip the learning entirely. Qonda aims to use AI as a tutor instead: one that asks what the learner already knows, gives hints before solutions, lets them attempt problems themselves, and explains where their reasoning went wrong.

*Qonda* means "understand" in isiZulu and isiXhosa, and *Uyaqonda?* ("Do you understand?") is the question a good tutor keeps asking. Qonda is a working name.

## Status

Pre-MVP, in the requirements and architecture phase. There is no application code yet. The main stack is chosen: C# and .NET throughout, with a Blazor WebAssembly learner app and PostgreSQL, hosted on an always-free Oracle Cloud server. A few smaller choices are still open. See the [ADR index](docs/decisions/README.md).

## What's here

| Path | Contents |
|---|---|
| [docs/product-brief.md](docs/product-brief.md) | The product brief: vision, requirements and learning philosophy. The source of truth for what is being built. |
| [docs/open-questions.md](docs/open-questions.md) | Ambiguities and missing requirements that still need answers. |
| [docs/architecture.md](docs/architecture.md) | The current design: the building blocks, how they interact and how the MVP loop moves through them. A first draft, under review. |
| [docs/decisions/](docs/decisions/README.md) | Architecture Decision Records (ADRs): one file per significant decision, with the options considered and the reasoning. |
| [docs/next-steps.md](docs/next-steps.md) | Current status, the plan, and what is waiting on a decision. Start here when picking the work back up. |
| [CLAUDE.md](CLAUDE.md) | Instructions for AI coding assistants working in this repository, including how `docs/next-steps.md` is kept current. |

## How the docs fit together

- The **brief** describes what the product must do. It changes through ordinary commits, so the history of every requirement stays visible.
- Anything unclear or missing in the brief is recorded as an **open question**.
- When a question is answered or a significant technical choice is made, the reasoning goes into an **ADR**, and the brief or open questions are updated to match.
- The **architecture** document describes the current design. The ADRs record why it looks the way it does.
