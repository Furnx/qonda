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
3. **Make the change, with tests.** Keep each branch to one piece of work.
4. **Run the checks locally** (see below) before pushing.
5. **Push and open a pull request:** `git push -u origin <branch>`, then `gh pr create --fill`, or use the link that `git push` prints.
6. **Wait for CI to pass and for a review.** Fix anything raised by pushing more commits to the same branch.
7. **Merge with "Squash and merge"**, so each pull request becomes one commit on `main`. Then delete the branch.

## Checks to run before pushing

CI runs the same checks, and a pull request isn't merged until they pass.

```
dotnet format Qonda.slnx --verify-no-changes
dotnet build Qonda.slnx -warnaserror
dotnet test --solution Qonda.slnx
```

If the first check fails, `dotnet format Qonda.slnx` fixes most problems automatically.

## Conventions

- **Code style** is defined in [.editorconfig](.editorconfig), which is the .NET SDK's standard conventions with a few Qonda choices. Editors, the build and `dotnet format` all follow it.
- **Analyzers** run at the `latest-recommended` level ([Directory.Build.props](Directory.Build.props)). Warnings fail the build in CI. Suppress a warning only with a comment explaining why.
- **Package versions** live in [Directory.Packages.props](Directory.Packages.props) (Central Package Management). Projects reference packages without a version.
- **Decisions:** significant decisions, including every technology choice, are recorded as ADRs in [docs/decisions/](docs/decisions/README.md) before code depends on them.
- **Secrets** (API keys, passwords, private keys) never go in the repository. See [.gitignore](.gitignore).
