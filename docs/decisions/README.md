# Architecture Decision Records

This folder records the significant decisions made about Qonda: what was decided, which options were considered, and why.

An Architecture Decision Record (ADR) is a short document that captures one decision at the time it is made. A single architecture document tends to be edited until it only describes the current design; ADRs keep the history of *why* the design looks the way it does, including the options that were rejected.

## When to write one

Write an ADR when a decision:

- is hard or expensive to reverse (for example, the backend language, the database, or how learners sign in);
- affects several parts of the system;
- involved choosing between real alternatives; or
- answers one of the [open questions](../open-questions.md).

Small, easily reversed choices don't need one.

## How to write one

1. Copy [template.md](template.md) to a new file named with the next number and a short title, for example `0001-choose-database.md`.
2. Fill in every section. Keep the rejected options and the reasons they lost; they are the most useful part later.
3. Set the status to **Proposed** while the decision is being discussed, and to **Accepted** once it is made.
4. Add the ADR to the index below.

By convention, an accepted ADR is not rewritten. If a decision changes, write a new ADR and set the old one's status to **Superseded by ADR-NNNN**, so the history stays intact.

## Index

| ADR | Title | Status |
|---|---|---|
| [0001](0001-enforce-teaching-rules-with-code-and-instructions.md) | Enforce the tutor's teaching rules with both code and instructions | Accepted |
| [0002](0002-use-csharp-and-dotnet-for-the-backend.md) | Use C# and .NET for the backend | Accepted |
| [0003](0003-build-lessons-once-after-upload.md) | Build lessons once after upload and keep them | Accepted |
| [0004](0004-one-modular-backend-split-only-when-needed.md) | Build the backend as one modular application, and split parts out only when needed | Accepted |
| [0005](0005-keep-all-code-in-one-repository.md) | Keep all the code in one repository | Accepted |
| [0006](0006-use-postgresql.md) | Use PostgreSQL as the database | Accepted |
| [0007](0007-use-aspnet-core-identity.md) | Use .NET's own sign-in (ASP.NET Core Identity) | Accepted |
| [0008](0008-pwa-for-the-proof-of-concept.md) | Build the learner app as a web app (PWA) for the proof of concept, with a phone app later | Accepted |
| [0009](0009-react-typescript-vite-for-the-learner-app.md) | Build the learner app with React and TypeScript, using Vite | Superseded by ADR-0011 |
| [0010](0010-ai-gateway-on-microsoft-extensions-ai.md) | Reach AI providers through Qonda's own AI operations, built on Microsoft.Extensions.AI | Accepted |
| [0011](0011-blazor-webassembly-for-the-learner-app.md) | Build the learner app with Blazor WebAssembly | Accepted |
| [0012](0012-send-email-through-resend-over-smtp.md) | Send email through Resend over SMTP, from Qonda's own domain | Accepted |
| [0013](0013-host-on-an-always-free-oracle-server.md) | Host the app and its database on an always-free Oracle Cloud server in Johannesburg | Accepted |
| [0014](0014-serve-the-learner-app-as-a-blazor-web-app.md) | Serve the learner app from the backend, as a Blazor Web App | Accepted |
