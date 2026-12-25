# Generic Indian ITR Research Kit

This kit contains reusable preparation, foreign-equity research, and independent-review instructions for Indian individual income-tax returns. It contains no taxpayer case history or taxpayer documents.

## Contents

- `.github/agents/india-itr-research.agent.md` — general research and preparation agent.
- `.github/skills/india-itr-preparer/` — source-first return preparation and reusable helper scripts.
- `.github/skills/india-itr-preparer/references/form67-itr-u-end-to-end-runbook.md` — detailed Form 67 and ITR-U steps, private workpaper schemas and validation gates.
- `.github/skills/india-itr-verifier/` — independent review checklist.
- `.github/skills/india-foreign-equity-itr/` — generic foreign shares, Schedule FA, FTC and Form 67 research workflow.

The foreign-equity skill deliberately excludes any case-history file. Keep each taxpayer's returns, identifiers, broker statements, worksheets, and case-specific notes outside this reusable kit.

Before committing or publishing changes, inspect staged, unstaged, and untracked files—including generated artifacts and metadata—for taxpayer identifiers, private financial figures, source documents, local paths, or case-specific narratives. Use an independent privacy review for material updates; a clean tracked-file list alone does not establish that the worktree is safe to publish.

## Use with Copilot CLI

The folder layout follows Copilot CLI conventions. To use the kit in a project, place its `.github/agents` and `.github/skills` directories in the project root's `.github/` directory, then start Copilot CLI from that project. Alternatively, start Copilot CLI from this kit directory.

### Start the research agent

From the kit's root directory, start a session with the agent:

```sh
copilot --agent india-itr-research
```

In an existing Copilot CLI session started from the kit (or a project containing its `.github/agents` and `.github/skills`), switch to it with:

```text
/agent india-itr-research
```

Use `/agent` to list the available agents.

## Important

Tax law, forms, utilities, rates, thresholds, deadlines and portal workflows change. Verify the exact assessment year's official Act, Rules, notified forms, instructions and utility before relying on any example or procedural note. This kit is research assistance, not tax or legal advice, and it does not file returns, submit forms, make payments, or respond to notices.

Use the scripts only with locally authorized documents and supported input formats. Review each script's limits in the runbook; a script output is a workpaper, not a completed return or legal conclusion.
