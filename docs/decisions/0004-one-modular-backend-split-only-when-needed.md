# ADR-0004: Build the backend as one modular application, and split parts out only when needed

- **Status:** Accepted
- **Date:** 2026-09-28
- **Deciders:** the owner
- **Related:** [ADR-0002](0002-use-csharp-and-dotnet-for-the-backend.md) (C# and .NET), [ADR-0003](0003-build-lessons-once-after-upload.md) (lessons built after upload), the building blocks in [the architecture](../architecture.md)

## Context

The architecture has nine backend building blocks: the API and accounts, the curriculum catalogue, material intake, lessons and questions, the tutor, the answer checker, the progress tracker, the AI gateway, and the data layer. The question is how they are packaged: as one program, or as several.

Three separate questions tend to get mixed together here:

- **Structure:** how many programs the backend is. That is what this ADR decides.
- **Hosting:** where the backend runs.
- **Repository:** where the code lives.

Other forces:

- **Team and hardware.** The owner is the only developer, and the laptop has 7.7 GB of RAM.
- **Cost.** Hosting costs should stay at zero.
- **Language.** The backend is C# ([ADR-0002](0002-use-csharp-and-dotnet-for-the-backend.md)), and other languages may be mixed in where needed.
- **Background work.** Lessons are built in the background after an upload ([ADR-0003](0003-build-lessons-once-after-upload.md)).

## Options considered

### Option 1: Plain single application

One program, with the code for all the blocks mixed together.

- Pros: quickest to start, and one thing to run.
- Cons: the blocks tangle over time, so the program gets hard to change or split up.

### Option 2: Modular single application

One program, divided into modules with enforced boundaries.

- Pros:
  - One thing to build, run and deploy.
  - Calls between modules are fast and can't fail on the network.
  - One database.
  - Modules can be split out into services later.
- Cons:
  - The boundaries rely on discipline and tooling.
  - One backend language.
  - A crash can take down the whole application, and everything scales together.

### Option 3: Main application plus a few services

Option 2, with one or two parts split out for a specific reason, such as a Python service for checking algebra. It can start as option 2.

- Pros: a split-out part can use the best language for its job, and most of the system stays simple.
- Cons:
  - Each split adds its own setup, interface, deployment and logs.
  - Calls to split-out parts go over the network and can fail.

### Option 4: A service per block (microservices)

- Pros:
  - Each part can be written, deployed and scaled on its own.
  - A crash in one needn't take down the others.
  - Suits many teams working in parallel.
- Cons:
  - About nine things to deploy, monitor and host.
  - Network calls can fail.
  - Data is usually split across services.
  - Heavy to run on the owner's laptop.

### Option 5: Serverless functions

Small functions that a cloud platform runs when a request or event arrives.

- Pros: no servers to manage, automatic scaling, and close to free when traffic is low.
- Cons:
  - Tied to one cloud provider.
  - Harder to run and debug locally.
  - Time limits on each run.
  - C# starts slowly after quiet periods.

This is partly a hosting choice: a whole application built as option 2 or 3 can also run on AWS Lambda.

### Option 6: A backend-as-a-service platform

Firebase or Supabase, for example, provides sign-in, a database, storage and functions.

- Pros: the fastest start. Your own services, in any language, can still use the platform's database and sign-in.
- Cons:
  - Ties the project to the platform.
  - The platform's own functions don't run C#.
  - Less backend code of your own.

This is partly a choice of what to take ready-made, and it can be combined with option 3.

## Decision

Option 3, starting as option 2. The backend is one C# application whose modules match the building blocks, with enforced boundaries between them. A part is split out into its own service only when there is a concrete reason, such as needing a library that only another language has. Each split is recorded in its own ADR.

Options 5 and 6 remain possible as hosting and as ready-made pieces, because they combine with this structure. The owner is considering two such pieces:

- **Hosting on AWS Lambda.** That is a hosting decision, needed before real learners use Qonda.
- **Supabase for the database and sign-in.** That belongs to the database decision.

Each gets its own ADR when it is decided.

## Consequences

- The module boundaries need enforcing, for example by making each module a separate project within one .NET solution. Modules talk to each other only through their public interfaces.
- There is one database for the whole application. Each module owns its own tables.
- The background work of building lessons can run from the same code, started by an upload, without becoming a separate service.
- Splitting a module out later is straightforward if its boundary has been kept clean, and costly if it hasn't.
- Revisit this if a part needs a different language, or needs to scale separately from the rest.
