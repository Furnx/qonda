# Plans

One file per approved piece of work, written **before** building starts. A plan is how the work gets done; the *why* behind big choices lives in the [ADRs](../decisions/README.md).

Plans exist so the work can be picked up by anyone, at any point: the owner working alone, a collaborator, or a different AI tool. Chat history can be lost, but a plan in the repository can't.

## How plans are used

1. A plan is proposed, discussed, and approved by the owner.
2. It's saved here as `<short-name>.md`, for example `chunk-b-lesson-from-database.md`, on the branch of the work it describes.
3. Its steps are ticked off (`- [x]`) as they're done, in the same pull request as the work.
4. The pull request's last change sets the plan's status to **Done**, as it will read once merged, so `main` is never out of date. Plans are kept as a record of how the work was done.

To pick up work mid-way: open the plan, read it, and continue from the first unticked step.

## Template

```markdown
# Plan: <name>

- **Status:** Proposed | Approved | In progress | Done
- **Approved:** <date>
- **Branch:** <branch name>
- **Related:** <ADRs, open questions, the chunk in docs/next-steps.md>

## Goal

What will work when this is done, in one or two sentences.

## Files

| Path | Change | Why |
|---|---|---|

## Steps

- [ ] 1. ...
- [ ] 2. ...

## Verification

How we'll know it works: the checks, tests, and anything to see by hand.

## Risks and notes

Edge cases, trade-offs that were chosen, and anything that surprised us along the way.
```
