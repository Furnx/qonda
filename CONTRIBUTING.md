# Contributing to Qonda

How work gets from an idea to `main`. The [README](README.md#running-it-locally) covers setting up and running Qonda. [docs/next-steps.md](docs/next-steps.md) shows what's being worked on.

## The workflow

Every change reaches `main` through a pull request. Nothing is committed to `main` directly.

1. **Start from the latest `main`:** `git switch main`, then `git pull`.
2. **Create a branch:** `git switch -c <type>/<short-name>`. The types are:
   - `feature/` for new behaviour;
   - `fix/` for bug fixes;
   - `chore/` for tooling and setup;
   - `docs/` for documentation only.
3. **Make the change, with tests.** Keep each branch to one piece of work. If it has a plan in [docs/plans/](docs/plans/README.md), follow it and tick off each step as you finish it.
4. **Update the status:** the "Resume here" box in [docs/next-steps.md](docs/next-steps.md), and the plan's checklist. Write them as they'll read once this is merged. They go in this same pull request, never a later one.
5. **Run the checks locally** (see below) before pushing.
6. **Push and open a pull request:** `git push -u origin <branch>`, then `gh pr create`. Give it a description: what changed, why, and how it was tested.
7. **Wait for CI to pass and for a review.** Fix anything raised by pushing more commits to the same branch. `gh pr checks <number>` shows the CI result. Never merge while it's failing.
8. **Merge with "Squash and merge"**, so each pull request becomes one commit on `main`. GitHub then deletes the branch there. Delete your local copy too: `git switch main`, `git pull`, then `git branch -D <branch>`. It needs `-D` (force), because a squash merge puts one new commit on `main`, so Git doesn't recognise the branch's own commits as merged. Deleting merged branches means any branch still listed is unfinished work.

## Picking the work back up, with or without an AI

The repository holds everything needed to continue. Nothing depends on a chat history.

1. **Check for unfinished work:** `git branch`. Any branch other than `main` is unfinished, so `git switch` to it: its "Resume here" box is the newest. If you're not sure whether a branch was merged, `gh pr list --state all` shows each branch's pull request and its state. With no other branch, get up to date: `git switch main`, then `git pull`.
2. **Read the "Resume here" box** at the top of [docs/next-steps.md](docs/next-steps.md). It says what was done last, and what's next.
3. **Open the plan.** If a plan in [docs/plans/](docs/plans/README.md) is in progress, continue from its first unticked step. If the next piece of work has no plan yet, write one from the template there before building.
4. **For the *why*:** the [ADRs](docs/decisions/README.md) explain every decision, and [docs/architecture.md](docs/architecture.md) shows the design.
5. **For the *how*:** Microsoft's official docs: [C#](https://learn.microsoft.com/dotnet/csharp/), [ASP.NET Core](https://learn.microsoft.com/aspnet/core/), [Blazor](https://learn.microsoft.com/aspnet/core/blazor/) and [EF Core](https://learn.microsoft.com/ef/core/).
6. **Then follow the workflow above:** branch, change, update the status, check, pull request.

**Stopping partway?** Update the "Resume here" box, then commit and push the branch, even if the work isn't finished. The work and its status are then on GitHub, not only on this computer. On another computer, clone the repository, and `git branch -r` lists the branches on GitHub.

**With an AI tool:** most AI coding tools read [AGENTS.md](AGENTS.md) automatically. If yours doesn't, start with: *"Read AGENTS.md and docs/next-steps.md, then tell me where things stand."*

## Checks to run before pushing

CI runs the same checks, and a pull request isn't merged until they pass.

```
dotnet restore Qonda.slnx --force
dotnet format Qonda.slnx --verify-no-changes
dotnet build Qonda.slnx -warnaserror
dotnet test --solution Qonda.slnx
```

- `--force` makes the restore run again, and with it NuGet's security audit. Without it, a restore with nothing new to do is skipped, so a newly published vulnerability only shows up in CI.
- If the format check fails, `dotnet format Qonda.slnx` fixes most problems automatically.
- If you have `make`, `make check` runs CI's exact commands from the [Makefile](Makefile), including CI's Release build. Windows doesn't include `make`.

## Conventions

- **Code style** is defined in [.editorconfig](.editorconfig), which is the .NET SDK's standard conventions with a few Qonda choices. Editors, the build and `dotnet format` all follow it.
- **Analyzers** run at the `latest-recommended` level ([Directory.Build.props](Directory.Build.props)). Warnings fail the build in CI. Suppress a warning only with a comment explaining why.
- **Package versions** live in [Directory.Packages.props](Directory.Packages.props) (Central Package Management). Projects reference packages without a version.
- **Decisions:** significant decisions, including every technology choice, are recorded as ADRs in [docs/decisions/](docs/decisions/README.md) before code depends on them.
- **Secrets** (API keys, passwords, private keys) never go in the repository. See [.gitignore](.gitignore).
