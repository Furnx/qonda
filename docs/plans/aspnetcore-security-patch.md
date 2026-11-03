# Plan: ASP.NET Core security patch (10.0.14)

- **Status:** Done
- **Approved:** 2026-11-03
- **Branch:** `fix/aspnetcore-security-patch`
- **Related:** [docs/next-steps.md](../next-steps.md). CI has failed on `main` since pull request 3 (2026-11-02).

## Goal

CI passes again, and Qonda builds and runs on a patched ASP.NET Core. On 2026-10-13 Microsoft published two high-severity remote-code-execution vulnerabilities in ASP.NET Core 10.0.12 and earlier: [CVE-2026-102870](https://github.com/advisories/GHSA-g27p-qf6j-c96c) and [CVE-2026-96230](https://github.com/advisories/GHSA-qjpx-jqm5-h2c4). NuGet's audit reports them as NU1903, which `-warnaserror` turns into a build error.

## Files

| Path | Change | Why |
|---|---|---|
| `Directory.Packages.props` | The three `Microsoft.AspNetCore.*` packages, 10.0.12 → 10.0.14 | 10.0.13 is the first fixed version. 10.0.14 (2026-10-25) is the latest, and also a security release |
| `global.json` | SDK 10.0.401 → 10.0.403 | The server and the tests run on the ASP.NET Core runtime installed with the SDK, which NuGet's audit can't see. SDK 10.0.403 brings runtime 10.0.14 |
| `docs/next-steps.md` | The "Resume here" box and the installed SDK version | Status goes in the same pull request as the work |
| `CONTRIBUTING.md`, `AGENTS.md` | `dotnet restore --force` joins the checks. Status is written as it will read once merged, and nothing is merged while CI is failing | The local checks missed the vulnerability because a cached restore skips the audit, and pull requests 3 and 4 were merged while CI was failing |
| `docs/plans/README.md` | The plan's status is set to Done in its own pull request | So `main` is never out of date |
| `Makefile` (added by the owner) | `make check` runs CI's exact commands, starting with a fresh restore | One command for all the checks, matching CI. Added to this pull request at the owner's choice |
| `.editorconfig` | `[Makefile]` uses tabs | `make` requires tabs, and the `[*]` section says spaces |

## Steps

- [x] 1. Save this plan and update the "Resume here" box.
- [x] 2. Update the package versions in `Directory.Packages.props`.
- [x] 3. Update the SDK version in `global.json`.
- [x] 4. Check: `dotnet restore Qonda.slnx --force` reports no NU1903, and the three checks in [CONTRIBUTING.md](../../CONTRIBUTING.md#checks-to-run-before-pushing) pass.
- [x] 5. Add the owner's Makefile, matched to CI's commands, and the tab rule in `.editorconfig`. Check that `make check` passes.
- [x] 6. Write this plan and the "Resume here" box as they'll read once merged. Then open the pull request, and merge only once CI is green.

## Verification

- `dotnet restore Qonda.slnx --force` shows no vulnerability warnings. `--force` makes the audit run again, rather than reusing the last restore's result.
- The format, build and test checks pass locally.
- CI passes on the pull request, and on `main` after merging.

## Risks and notes

- With `global.json` at 10.0.403, a machine needs that SDK or a later one in the 10.0.4xx band to build. CI installs it automatically.
- Patch releases aren't meant to change behaviour, and the test would catch it if one did.
- Suppressing NU1903 was ruled out. Suppression is for false alarms, not real vulnerabilities.
- Why local checks passed while CI failed: NuGet only audits during a real restore. Locally, nothing had changed since the last restore, so it was skipped, and the old result was reused. CI starts from a clean machine every time.
