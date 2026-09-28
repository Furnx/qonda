# ADR-0005: Keep all the code in one repository

- **Status:** Accepted
- **Date:** 2026-09-28
- **Deciders:** the owner
- **Related:** [ADR-0004](0004-one-modular-backend-split-only-when-needed.md) (one modular backend)

## Context

The `qonda` repository already holds the docs, the ADRs and CLAUDE.md. The code for the backend and the learner app, and any service split out later, has to live somewhere. The owner is the only developer for now.

## Options considered

### Option 1: One repository for everything (monorepo)

The code goes into folders in this repository, next to the docs.

- Pros:
  - A change that touches the backend and the app is one commit, reviewed together.
  - The docs, ADRs and CLAUDE.md sit next to the code, for the owner and for AI assistants.
  - There's one place to set up.
- Cons:
  - Access is all or nothing.
  - Automated builds have to skip parts that didn't change.
  - .NET and web tooling share one repository.
  - The history mixes all the parts.

### Option 2: One repository per part (polyrepo)

This repository keeps the docs, and each part gets its own repository, such as `qonda-backend` and `qonda-web`.

- Pros:
  - Access, history and builds are separate for each part.
  - Each repository stays small.
- Cons:
  - A change across parts needs coordinated commits in several repositories.
  - The docs live apart from the code.
  - Shared code has to be packaged to be reused.

## Decision

Option 1, for now: all code lives in this repository. The owner may split it later if a reason appears, for example giving someone access to only one part.

## Consequences

- The folder layout for the code is decided when the walking skeleton is built.
- Language- and tool-specific rules are added to `.gitignore` as each part is created, such as .NET's build folders and the web app's `node_modules`.
- Automated builds, when they're added, should build and test only the parts a change touches.
- Splitting later means moving a folder's code and history into a new repository. That is easier while parts stay within the boundaries of [ADR-0004](0004-one-modular-backend-split-only-when-needed.md).
