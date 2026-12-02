# CLAUDE.md

Working instructions for this repository. Read this file first, then the documents it links to. It does not repeat them.

## What this is

An offline workbench for a frontend maintainer: run original synthetic UI fixtures in a fresh Chrome context, record forward and backward focus paths, a named control check and a clipping measurement, select a baseline, compare a candidate, add manual review notes, and reopen or export the result after a restart. Python 3, SQLite, `127.0.0.1` only, bundled fixtures.

**Only the scaffold exists; there is no product behaviour yet.** The repository holds the plan, the delivery tooling, the runnable scaffold and the backlog in epic #1. Commands marked planned below do not work yet. Do not describe a planned thing as working, and do not claim a passing baseline: there is none.

## Sources of truth

| Topic | Document |
|---|---|
| Product scope, design, fixtures with expected values | [docs/PROJECT-PLAN.md](docs/PROJECT-PLAN.md) |
| Planned module map, freeze points, planned versus implemented | [docs/architecture.md](docs/architecture.md) |
| Backlog | Epic issue #1 and its child tickets on GitHub. The epic's table is authoritative for order, dependencies and estimates; tickets state their own owner-decision defaults. |
| Loop setup and its limits | [LOOP.md](LOOP.md), [loop-constraints.md](loop-constraints.md) |
| Project subagents, origin and local changes | [.claude/agency-agents/README.md](.claude/agency-agents/README.md) |
| Ticket workflow and the step at which each role runs | [.claude/skills/implement-ticket/SKILL.md](.claude/skills/implement-ticket/SKILL.md), section "Agent roles" below |
| How a ticket goes from the queue to a merged pull request, who may do what | "Delivery workflow" and "Merge rule" below |
| UI and copy rules, design tokens | [docs/ui-quality.md](docs/ui-quality.md), [docs/design-tokens.md](docs/design-tokens.md) |
| Decisions the owner made, with dates | [docs/owner-decisions.md](docs/owner-decisions.md) |

The plan wins for product design; the epic and tickets win for order and scope. A ticket that changes a contract fixes the plan in the same pull request.

## Stack and constraints

- Python 3, standard library, SQLite and the already installed Python Playwright package; no package or browser download in any launch, fixture or test step.
- Serves bundled HTML, CSS and ES modules and a small JSON API on `127.0.0.1`. No build step.
- One local SQLite database in an explicit data directory, one active run at a time.
- Limits: 4 families, 4 versions per family, 2 viewports per run, 12 keyboard actions and 8 check rows per viewport, 8 KiB per diagnostic, 256 KiB per report.
- Offline: only the bundled fixture origin is reachable from the worker. Original synthetic fixtures only; no URL entry, custom script upload, crawler, credentials or personal content.
- Observations only: no WCAG grade and no overall accessibility percentage. Visual focus visibility, keyboard operability and assistive-technology behaviour stay with a human reviewer.
- A runtime version change, a dependency, an external request or a non-loopback listener needs the owner's approval first, not a pull request.

## Commands

Python 3 with an installed Python Playwright package and Chrome or Chromium for the browser steps. No install step is run by the project.

| Purpose | Command | Status |
|---|---|---|
| Tests | `python -m unittest discover -s tests` | real (scaffold) |
| Help and version | `python -m app --help` and `--version` | real (scaffold) |
| Verify setup | `python -m app setup` | planned: #2 |
| Open the app | `python -m app serve --port 8770 --data-dir ./data` | planned: #2 and #6 |

## Architecture boundaries

The planned module map is in [docs/architecture.md](docs/architecture.md). Invariants every change must keep (the plan is the source):

- Manifest validation, browser capture, check evaluation, storage, comparison, reports and rendering stay separate. The browser UI shows server results and never decides an outcome.
- Paths, expectation values and selectors come only from the fixture catalog. The catalog caps are four families, four versions per family, two viewports per run, twelve keyboard actions per viewport and eight check rows per viewport.
- Validate the manifest before any worker launch: reject duplicate family and version pairs, duplicate stable check keys, missing targets, unbundled routes, out-of-range viewports and unsupported schema versions.
- Digests use a defined ordering and canonical JSON, so identical fixture inputs give identical digests. The asset digest identifies a revision; the shared contract hash identifies the steps and expectations compared.
- Each viewport runs in a fresh browser context at device scale factor 1 after the ready marker. Focus moves only through real Playwright keyboard input; no test sets focus between steps. Unknown or absent targets stay visible in the trace.
- FWD is four Tab results, REV is three Shift+Tab results from the final forward position, NAME is the role locator with the exact name checked against the declared key, OVER passes at an excess of one CSS pixel or less. The tool reports observations, never a WCAG grade or a percentage.
- A check failure is not a runner error. A timeout, missing marker, duplicate key, unavailable browser or broken contract ends capture with a typed error and zero result rows. A complete run has every expected row exactly once.
- Comparison runs by viewport and stable check key and reports new failure, fixed, unchanged failure and unchanged pass. A different measurement profile is incomparable and shows the mismatched fields. Missing data never counts as success or a fix.
- A run is stored as queued before its worker starts. One active run per data directory, enforced by a startup lock. Unfinished rows at startup become interrupted; a retry is a new run linked to its predecessor.
- A request ID makes a start idempotent: the same inputs return the existing run, different inputs are a conflict. The final write changes running to complete and inserts all evidence rows in one transaction; late output after cancel is discarded.
- Baseline and manual review updates carry a revision; a stale update returns a conflict and keeps the existing selection or note. Review changes never alter captured measurements. An observed issue needs a note.
- The worker may request only the local fixture origin, including navigations and embedded assets, with service workers blocked, a clean temporary profile and normal browser isolation. A blocked external request is recorded, never sent.
- The server binds `127.0.0.1`, serves assets from a fixed bundle map, verifies same-origin on mutations, uses parameterized SQLite statements and caps request fields and result sizes. Diagnostics are limited to 8 KiB and a report to 256 KiB.
- Fixture content, ARIA snapshots and diagnostics are rendered as text, never as HTML, in the workbench and in exported HTML. Reports hold no script, no network reference, no credential and no environment path.
- Native buttons and labelled fields, status in a polite live region with text beside any colour, a shortcut link to evidence, focus kept through polling and returned to the trigger when the evidence panel closes, and narrow layout that scrolls only the raw evidence.

## Git workflow

- `main` is the default branch. Work on one branch per ticket: `<issue-number>-<short-slug>`. Never commit to `main`.
- Small commits with imperative subjects and a type prefix (`feat:`, `fix:`, `docs:`, `test:`, `chore:`).
- Order for every ticket: local evidence, review gate, acceptance gate, then a draft pull request that says `Part of epic #1` and `Closes #<ticket>`, then CI on that draft, then `gh pr ready` only when CI is green, then merge or hand over as the merge rule below says.
- Do not push, open or merge a pull request unless the owner asked in the current session; starting `/next-ticket` is that request for its whole run. Only the owner releases. Do not push to `main` or force-push.
- Never commit a data directory (`data/`), `.env*`, or build output.
- Do not change `.claude/`, `LOOP.md`, `loop-constraints.md` or `loop-budget.md` as part of a feature ticket.
- Open owner decisions on a ticket are settled with the ticket's stated default. Where a ticket states none, take the conservative option and say so in the pull request.

## Merge rule

An agent merges its own pull request only when all four hold:

1. Every check is green on the current head commit, no step was skipped that should have run, and the review gate passed on that commit.
2. It is small: under 100 changed lines in total (additions plus deletions, lock files not counted).
3. It is low risk: it does not touch dependencies or lock files, CI or `.github/`, agent configuration (`.claude/`), `CLAUDE.md` or `AGENTS.md`, security-relevant code (parsing of untrusted input, file or network access, origin checks), a stored or exchanged data format, the licence or a release, and it has no business, cost or pricing effect.
4. It settles no open owner decision and makes no design decision that is hard to reverse.

Merge it with `gh pr merge <n> --squash --delete-branch --match-head-commit <head sha>`. Never use `--admin`, and never merge with a red or running check.

Everything else is for the owner: mark the pull request ready, comment on it "Owner review needed:" with the rule it fails, and go on with work that does not depend on it. When in doubt, ask for the review.

## Evidence before a ticket is called done

Paste real output into the pull request; never summarise a run you did not make.

1. For each acceptance criterion of the issue: the name of the test that proves it, or the exact step and what was observed.
2. The full output of `python -m unittest discover -s tests` locally, and the link to the green CI run on the draft pull request (standard-library tests only; CI has no browser).
3. For a capture change: the Chrome and Playwright versions, the fixture ID, the command and the recorded rows against the plan's fixture table.
4. For a check change: the hard-coded expected row from the plan and the observed value, including the one-pixel threshold cases.
5. For a UI change: the Chrome version, the steps, what was observed, and that the page made no external request.
6. `git status` shows no stray files, and no dependency, external URL or non-loopback listener was added.
7. Anything not verified, said plainly.

## Stop rules

These limits override any "repeat until", "look again", "NEEDS WORK by default" or "only after both gates passed" wording in skills, playbooks and role files.

- One prompt, one ticket. When the ticket is handed off, end the turn. Never start another ticket on your own.
- A finding is material only if it is a bug, a security problem, a failed acceptance criterion or a failing check. Everything else goes into the pull request as a follow-up and does not reopen the work.
- Specialist reviewers (the roles run after coding, before the gates) run once.
- Code Reviewer and Reality Checker run at most two rounds each; round two is the review after the last fix. After round two make no further code edits. If a material finding is still open, hand off anyway as the playbook says (a draft pull request, or a report when no pull request was asked for or GitHub cannot be reached): both gates having run on the current diff is enough. List the finding under "Open findings" and end the turn.
- Reality Checker checks only the ticket's acceptance criteria against the evidence and passes when every criterion has evidence. "NEEDS WORK by default" and "2-3 revision cycles" in its role file do not apply.
- CI: at most one fix push per ticket. It gets one review round of each gate on the new diff; if CI is still red after that, stop and report.
- Stuck: when the same check fails three times in a row, or a fix undoes an earlier fix, stop and report what blocks you.
- Never poll, sleep or watch. To wait for something outside the session, end the turn.

## Agent roles

Project subagents are in `.claude/agents/`: nine Agency Agents roles and `loop-verifier`, which belongs to the Loop setup. Each Agency Agents role file starts with a section "In this repository", written for this project. That section and this file override the generic text below it. Sources, licence, local changes and the name collision with a user-level install are in [.claude/agency-agents/README.md](.claude/agency-agents/README.md).

When asked to implement, continue or finish a GitHub issue, follow the playbook [`.claude/skills/implement-ticket/SKILL.md`](.claude/skills/implement-ticket/SKILL.md). Claude Code loads it on its own for ticket work; `/implement-ticket <issue number>` starts it by hand. Delegate to the roles without waiting to be asked: each role's `description` ends with a "Use proactively ..." sentence, which is what makes Claude Code delegate. The playbook gives the exact trigger of each role.

| When | Roles | Access |
|---|---|---|
| Before coding | Software Architect | `Read, Grep, Glob` |
| While coding | Backend Architect, Database Reliability Engineer, Frontend Developer | can edit |
| After coding, when the trigger matches | Application Security Engineer, Accessibility Auditor | `Read, Grep, Glob` |
| After coding, when the trigger matches | API Tester | can edit |
| Gate on every ticket | Code Reviewer on the full diff, at most two rounds (Stop rules in `CLAUDE.md`) | `Read, Grep, Glob` |
| Acceptance gate on every ticket, after Code Reviewer | Reality Checker on each acceptance criterion and the recorded evidence, and that CI is configured to run the checks (no CI result is needed yet) | `Read, Grep, Glob` |

- The two gates run on every ticket, whatever its size. A ticket is not called done before both have passed.
- Roles limited to `Read, Grep, Glob` cannot run commands. Give them the diff, the acceptance criteria and whatever command output exists.
- The session or role that wrote a change does not count as its reviewer.
- If a role is missing or cannot be delegated to, the session does the before-coding, while-coding and specialist steps itself and says so. It cannot pass the two gates on its own change: do not push or open the pull request. Stop, report that the gates could not run, and leave the run for the owner. This overrides the playbook's sentence "do that step yourself" for the two gates.
- In the pull request description, list under "Agent roles run" each role that ran, what it was asked and its verdict, and any step done without a role.

## Delivery workflow

How a ticket reaches `main`. Each piece is described in its own file; this part only links them.

- **Start:** the owner runs `/next-ticket` ([`.claude/skills/next-ticket/SKILL.md`](.claude/skills/next-ticket/SKILL.md)); it picks leaf tickets one after another (never a `tracking` parent or a ticket with open sub-issues; the last sub-issue's pull request also closes the parent), creates the branch and worktree for each, and runs the playbook [`.claude/skills/implement-ticket/SKILL.md`](.claude/skills/implement-ticket/SKILL.md). `/next-ticket <issue number>` works one ticket only. Nothing is scheduled.
- **Gate hook:** [`.claude/hooks/role_gate.py`](.claude/hooks/role_gate.py) blocks `gh pr create`, `gh pr ready` and `gh pr merge` until Code Reviewer and Reality Checker ran after the last code edit. `ROLE_GATE=off` in the environment Claude Code is started from switches it off for that session; only the owner does that.
- **Permissions:** [`.claude/settings.json`](.claude/settings.json). Nothing asks first, so a started run is not interrupted; the scope rule of the playbook and the merge rule above are the controls. Force pushes, pushes to `main`, merges with `--admin`, `git reset --hard`, `git clean`, deleting the repository, releases and reads of `.env` are denied.
- **CI:** [`.github/workflows/ci.yml`](.github/workflows/ci.yml). Every job must be green on the current diff before a pull request is marked ready or merged. The agent waits with `gh pr checks <n> --watch`; where the host cannot wait, it ends its turn with "Draft pull request #N is waiting for CI" and reads `gh pr checks` once when woken. Reviewers read the diff and evidence from `.claude/state/review/`. An acceptance step that needs a person is listed under "Owner checks" in the pull request, and such a pull request waits for the owner.
- **Pull request:** [`.github/pull_request_template.md`](.github/pull_request_template.md). Tickets use [`.github/ISSUE_TEMPLATE/implementation-ticket.md`](.github/ISSUE_TEMPLATE/implementation-ticket.md).
- **Labels:** `status:ready`, `status:blocked`, `status:in-progress`, `needs-decision`, `tracking` (parent container, never worked; its sub-issues are the work items).
- **Changelog:** every ticket pull request adds one line under Unreleased in [CHANGELOG.md](CHANGELOG.md).
- **UI and copy:** [docs/ui-quality.md](docs/ui-quality.md); the `ui-ux-pro-max` and `unslop` skills are in `.claude/skills/`. Colours come from the shared design tokens in `web/tokens.css` ([docs/design-tokens.md](docs/design-tokens.md)); new UI adds no colour literals.
- **Decisions:** [docs/owner-decisions.md](docs/owner-decisions.md). Security reports: [SECURITY.md](SECURITY.md).
- **Merge and release:** an agent merges only what the merge rule above allows and asks the owner to review the rest. Only the owner releases ([docs/RELEASING.md](docs/RELEASING.md)).

## Loop

Issue triage runs at L1: report-only, started by hand, no scheduler, no GitHub writes. Ticket work is not a loop run. See [LOOP.md](LOOP.md).

<!-- sdlc-kit:tools start -->
## Tools: one per job

Each job has one tool. Do not run a second tool for the same job, and do not install other skills or plugins in a ticket. Where a user-level skill and a repository skill do the same job, use the repository one.

| Job | Tool | Rule |
|---|---|---|
| Ticket flow | `/next-ticket`, `/implement-ticket`, Loop triage | Leads. Other skills help inside a ticket; none of them picks, splits or merges tickets. |
| End-to-end technical spec | `/tech-spec` (owner-started): architecture, infra, backend, data, DevOps, frontend, security, privacy, observability, cost, one specialist per section | Before the first ticket and before a change to a boundary, data model, deployment or cost. |
| Specs and design documents | Elephant-Goldfish: Spec drafts with fresh-eyes reviewers (`/egm:egm-draft`, `/egm:egm-review`), and the drift report that compares documents with the code (`/egm:egm-drift-report`) | Its reviewers are extra readers, not a gate. |
| Test-first work | `tdd` | Use for any ticket that changes behaviour. |
| Hard bugs and slow paths | `diagnosing-bugs` | Before guessing at a fix. |
| Module boundaries | `codebase-design` | When a ticket adds or changes an interface or a seam. |
| Open logic or UI question | `prototype` | Throwaway code on its own branch, never merged. |
| Milestone retrospective | `/retro` (owner-started; reads `writing-for-agents`) | After each milestone: propose changes to checks, standards and `CLAUDE.md`; the owner decides. |
| Code security review | `/security-audit` (owner-started, Cloudflare): reads the code for exploitable bugs and proposes the smallest fix | Before a release and on changes to auth, permissions, data access or parsing, only on this repository's own code. Without an OS sandbox (no network, empty environment) it only reads source; never give it real secrets. Start with the `quick` profile or a budget: one run finds about half of what several find. Its validators need WSL, Linux or macOS. |
| Code quality | Code Reviewer and Reality Checker | The gates decide; nothing replaces them. |
| UI | `ui-ux-pro-max` to start a screen, `docs/ui-quality.md` to check it | Binding for every changed screen. |
| Copy | `unslop` | User-facing text, documentation and pull request text. |

Third-party tools and their licences: [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

## Stop rules

These limits override any "repeat until", "look again", "NEEDS WORK by default" or "only after both gates passed" wording in skills, playbooks and role files.

- One prompt, one ticket. When the ticket is handed off, end the turn. Never start another ticket on your own.
- A finding is material only if it is a bug, a security problem, a failed acceptance criterion or a failing check. Everything else goes into the pull request as a follow-up and does not reopen the work.
- Specialist reviewers (the roles run after coding, before the gates) run once.
- Code Reviewer and Reality Checker run at most two rounds each; round two is the review after the last fix. After round two make no further code edits. If a material finding is still open, hand off anyway as the playbook says (a draft pull request, or a report when no pull request was asked for or GitHub cannot be reached): both gates having run on the current diff is enough. List the finding under "Open findings" and end the turn.
- Reality Checker checks only the ticket's acceptance criteria against the evidence and passes when every criterion has evidence. "NEEDS WORK by default" and "2-3 revision cycles" in its role file do not apply.
- CI: at most one fix push per ticket. It gets one review round of each gate on the new diff; if CI is still red after that, stop and report.
- Stuck: when the same check fails three times in a row, or a fix undoes an earlier fix, stop and report what blocks you.
- Never poll, sleep or watch. To wait for something outside the session, end the turn.
<!-- sdlc-kit:tools end -->
