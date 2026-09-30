# Qonda: notes for AI assistants

Qonda is an AI tutoring platform for South African high-school learners. It is pre-MVP: the walking skeleton is being built. The stack is C# and .NET throughout, with a Blazor WebAssembly learner app and PostgreSQL, hosted on an always-free Oracle Cloud server. The [ADR index](docs/decisions/README.md) lists every decision.

## Building and testing

The [README](README.md#running-it-locally) has the commands, and [CONTRIBUTING.md](CONTRIBUTING.md) has the checks to run before handing work over: `dotnet format Qonda.slnx --verify-no-changes`, `dotnet build Qonda.slnx -warnaserror` and `dotnet test --solution Qonda.slnx`. Tests use Microsoft.Testing.Platform (set in `global.json`). Code style comes from `.editorconfig`, and package versions from `Directory.Packages.props`.

## At the start of every session

Read [docs/next-steps.md](docs/next-steps.md) before anything else. It holds the current status, the plan, and what is waiting on a decision. Briefly tell the person you're working with where things stand and what the current step is.

## Keep docs/next-steps.md current

A session can end without warning, so update the file as you go rather than at the end. Update it in the same turn whenever:

- a decision is made (record the decision itself in the brief or an ADR; next-steps.md only summarises it and links there);
- a step of the plan starts or finishes;
- a question is put to someone for a decision, or someone answers one;
- new work or a new blocker appears.

Keep it a snapshot of the current state, not a log. Remove items once they are done (git history keeps them), and update the "Last updated" line. Say in your reply when you've changed the file, so it gets committed with the rest of the work.

If the person says they are wrapping up, check that the file reflects everything from the session.

## Project conventions

- Do not commit or push. The person you're working with does that themselves.
- Work reaches `main` only through pull requests. Before changing files, check the current branch. If it's `main`, ask for a branch to be created first. Documentation updates can ride along on the branch of the work they describe.
- [docs/product-brief.md](docs/product-brief.md) is the source of truth for requirements. Sections 1–17 are the owner's original text; add new sections rather than rewriting them.
- Open questions live in [docs/open-questions.md](docs/open-questions.md), and their IDs are permanent.
- Significant decisions, including every technology choice, are recorded as ADRs in [docs/decisions/](docs/decisions/README.md) before any code depends on them.
