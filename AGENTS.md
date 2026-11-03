# Qonda: notes for AI assistants

These instructions are for any AI coding assistant working in this repository, whatever the tool or model. `CLAUDE.md` only points here.

Qonda is an AI tutoring platform for South African high-school learners. It is pre-MVP: the walking skeleton is being built. The stack is C# and .NET throughout, with a Blazor WebAssembly learner app and PostgreSQL, hosted on an always-free Oracle Cloud server. The [ADR index](docs/decisions/README.md) lists every decision.

## At the start of every session

1. Check for unfinished work: run `git branch`. Merged branches are deleted, so any branch other than `main` is unfinished, and its copy of docs/next-steps.md is the newest. If one exists and isn't checked out, tell the person and suggest switching to it.
2. Read the **"Resume here"** box at the top of [docs/next-steps.md](docs/next-steps.md), then the rest of that file. It holds the current status, the plan, and what is waiting on a decision.
3. If a plan is in progress, read it in [docs/plans/](docs/plans/README.md) and find the first unticked step.
4. Briefly tell the person you're working with where things stand and what the next action is.

The repository is the source of truth. Chat history may be lost, so anything needed to continue the work must be written in the repository.

## Building and testing

The [README](README.md#running-it-locally) has the commands, and [CONTRIBUTING.md](CONTRIBUTING.md) has the checks to run before handing work over: `dotnet restore Qonda.slnx --force` (so NuGet's security audit runs again), `dotnet format Qonda.slnx --verify-no-changes`, `dotnet build Qonda.slnx -warnaserror` and `dotnet test --solution Qonda.slnx`. `make check` runs CI's exact commands, if `make` is installed. Tests use Microsoft.Testing.Platform (set in `global.json`). Code style comes from `.editorconfig`, and package versions from `Directory.Packages.props`.

## Keep docs/next-steps.md current

A session can end without warning, so update the file as you go rather than at the end. Update it in the same turn whenever:

- a decision is made (record the decision itself in the brief or an ADR; next-steps.md only summarises it and links there);
- a step of the plan starts or finishes;
- a question is put to someone for a decision, or someone answers one;
- new work or a new blocker appears.

Keep the **"Resume here"** box short and accurate: the last thing done (with its date), the next concrete action, why, and anything blocked. **Status updates go in the same pull request as the work they describe, never a later one**, whoever does the work.

Keep the rest of the file a snapshot of the current state, not a log. Remove items once they are done (git history keeps them), and update the "Last updated" line. Say in your reply when you've changed the file, so it gets committed with the rest of the work.

If the person says they are wrapping up, check that the file reflects everything from the session, and remind them to commit and push the branch even if the work is unfinished.

## Plans

Every approved plan is saved in [docs/plans/](docs/plans/README.md) **before** building starts, with a checklist of steps. Tick steps off as they're done, in the same pull request as the work. Someone picking up mid-way, a person or another tool, continues from the first unticked step.

## Project conventions

- Do not commit or push. The person you're working with does that themselves.
- Work reaches `main` only through pull requests. Before changing files, check the current branch. If it's `main`, ask for a branch to be created first. Documentation updates go on the branch of the work they describe.
- [docs/product-brief.md](docs/product-brief.md) is the source of truth for requirements. Sections 1–17 are the owner's original text; add new sections rather than rewriting them.
- Open questions live in [docs/open-questions.md](docs/open-questions.md), and their IDs are permanent.
- Significant decisions, including every technology choice, are recorded as ADRs in [docs/decisions/](docs/decisions/README.md) before any code depends on them.
