# Qonda

An AI-powered learning platform for South African high-school learners, built around one principle from the [product brief](docs/product-brief.md):

> Don't just give the learner the answer. Help the learner arrive at and understand the answer.

Many learners already use AI chatbots to complete homework, which can skip the learning entirely. Qonda aims to use AI as a tutor instead: one that asks what the learner already knows, gives hints before solutions, lets them attempt problems themselves, and explains where their reasoning went wrong.

*Qonda* means "understand" in isiZulu and isiXhosa, and *Uyaqonda?* ("Do you understand?") is the question a good tutor keeps asking. Qonda is a working name.

## Status

Pre-MVP. The design is done, and the walking skeleton is being built: the thinnest end-to-end version of the learning loop. The stack is C# and .NET throughout, with a Blazor WebAssembly learner app and PostgreSQL, hosted on an always-free Oracle Cloud server. See the [ADR index](docs/decisions/README.md).

## Running it locally

You need the .NET 10 SDK. [global.json](global.json) pins the version. From the repository root:

```
dotnet build
dotnet test --solution Qonda.slnx
dotnet run --project src/Qonda.Server --launch-profile https
```

Then open https://localhost:7071. The learner app runs in the browser, and its home page shows a message from the backend.

To make a change, follow [CONTRIBUTING.md](CONTRIBUTING.md): the branch and pull-request workflow, the checks to run before pushing, and the code conventions.

## What's here

| Path | Contents |
|---|---|
| [src/Qonda.Server/](src/Qonda.Server) | The ASP.NET Core host: serves the learner app, hosts the API, and wires up the backend's modules ([ADR-0014](docs/decisions/0014-serve-the-learner-app-as-a-blazor-web-app.md)). |
| [src/Qonda.Client/](src/Qonda.Client) | The learner app, in Blazor WebAssembly. It runs in the learner's browser. |
| [src/Qonda.Contracts/](src/Qonda.Contracts) | Types shared by the server and the learner app, such as API requests and responses. |
| [tests/](tests) | Automated tests (xUnit). |
| [deploy/](deploy) | Everything specific to where Qonda runs, such as the Oracle server tools. |
| [docs/product-brief.md](docs/product-brief.md) | The product brief: vision, requirements and learning philosophy. The source of truth for what is being built. |
| [docs/open-questions.md](docs/open-questions.md) | Ambiguities and missing requirements that still need answers. |
| [docs/architecture.md](docs/architecture.md) | The current design: the building blocks, how they interact and how the MVP loop moves through them. A first draft, under review. |
| [docs/decisions/](docs/decisions/README.md) | Architecture Decision Records (ADRs): one file per significant decision, with the options considered and the reasoning. |
| [docs/next-steps.md](docs/next-steps.md) | Current status, the plan, and what is waiting on a decision. Start with its "Resume here" box when picking the work back up. |
| [docs/plans/](docs/plans/README.md) | One plan per piece of work, written before building, with a checklist ticked off as it's done. |
| [CONTRIBUTING.md](CONTRIBUTING.md) | How work reaches `main`, the checks to run, the conventions, and how to pick the work back up with or without an AI. |
| [AGENTS.md](AGENTS.md) | Instructions for any AI coding assistant working in this repository. [CLAUDE.md](CLAUDE.md) points to it. |

## How the docs fit together

- The **brief** describes what the product must do. It changes through ordinary commits, so the history of every requirement stays visible.
- Anything unclear or missing in the brief is recorded as an **open question**.
- When a question is answered or a significant technical choice is made, the reasoning goes into an **ADR**, and the brief or open questions are updated to match.
- The **architecture** document describes the current design. The ADRs record why it looks the way it does.
- A **plan** says how a piece of work gets done, step by step. **next-steps.md** says where things stand right now. Together they let anyone pick the work back up without a chat history.
