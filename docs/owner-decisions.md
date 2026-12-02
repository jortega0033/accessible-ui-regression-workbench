# Owner decisions

A dated record of the decisions made for this repository, so the rules do not depend on anyone's memory of a conversation. Changing any entry needs the owner. An agent that finds a decision blocking a ticket stops and says so.

The owner made decisions 1 to 10 and 12 for all repositories that get the SDLC kit (on 2026-11-22; 4, 5 and 9 changed on 2026-11-27), and asked on 2026-12-02 to apply the kit here (jortega0033/sdlc-kit v1.4.0). Each row says who decided.

| # | Decision | Source | Date | Implemented in |
|---|---|---|---|---|
| 1 | The instructions, tooling and playbook live on the default branch (`main`). | decided by the owner | 2026-11-22 | `CLAUDE.md`, `.claude/`, `.github/` |
| 2 | Persona agents run automatically during ticket work and carry instructions tailored to this project. | decided by the owner | 2026-11-22 | `.claude/agents/`, `.claude/agency-agents/README.md`, `CLAUDE.md` "Agent roles" |
| 3 | Every open ticket is about app implementation; tooling is installed, not ticketed. | decided by the owner | 2026-11-22 | `.claude/`, `.github/`, `docs/` |
| 4 | Agents take tickets to a pull request and merge the small, low-risk ones themselves; anything critical (business, cost, security, dependencies, CI, agent configuration, hard decisions) waits for the owner's review. Only the owner releases. | decided by the owner | 2026-11-27 | `CLAUDE.md` "Merge rule", `.claude/skills/next-ticket/SKILL.md`, `docs/RELEASING.md` |
| 5 | No scheduler. Ticket work starts only on the owner's go signal (`/next-ticket`), because the repository is used to train AI models. Once started, a run goes on ticket after ticket without stopping. | decided by the owner | 2026-11-27 | `.claude/skills/next-ticket/SKILL.md` |
| 6 | A review gate hook blocks opening, readying or merging a pull request until the gate roles have run after the last code edit. | decided by the owner | 2026-11-22 | `.claude/hooks/role_gate.py`, `.claude/settings.json` |
| 7 | Loop Engineering stays at L1, report-only and unscheduled. | decided by the owner | 2026-11-22 | `LOOP.md`, `loop-constraints.md`, `loop-budget.md` |
| 8 | Continuous integration runs on Linux and Windows; the default branch requires a pull request and green checks. | decided by the owner | 2026-11-22 | `.github/workflows/ci.yml`; branch protection is a repository setting |
| 9 | Permission rules: documented commands and merges are allowed, and nothing asks first, so a started run is not interrupted. Denied: force pushes, pushes to the default branch, merges with `--admin`, `git reset --hard`, `git clean`, deleting the repository, releases and reads of secrets. | decided by the owner | 2026-11-27 | `.claude/settings.json` |
| 10 | Open decisions on tickets are settled with the ticket's stated default; where a ticket states none, the conservative option is taken and flagged in the issue. | decided by the owner | 2026-11-22 | The list below; the issues themselves |
| 11 | Nothing is installed for this project. Python is already on the owner's PC, and the plan uses the already installed Python Playwright package and an existing Chrome or Chromium; no package or browser download is made. | recommended by the orchestrator, following the plan ("an already installed Python Playwright package", "no background install") | 2026-12-02 | `CLAUDE.md` "Commands", `.github/workflows/ci.yml` |
| 12 | The ten UI rules in `docs/ui-quality.md` are binding, and the `ui-ux-pro-max` and `unslop` skills are installed in the repository and used for UI work and for copy. | decided by the owner | 2026-11-22 | `docs/ui-quality.md`, `.claude/skills/` |
| 13 | Visual system: the Pipenzo Flow look tokens. | decided by the owner | 2026-11-23 | `web/tokens.css`, `docs/design-tokens.md` |
| 14 | Token rules 14-D1 to 14-D4. | 14-D1 use of yellow decided by the owner; how it is drawn, and 14-D2 to 14-D4, recommended by the orchestrator and adopted under the owner's delegation of 2026-11-23 | 2026-11-23 | `docs/design-tokens.md`; applied in UI tickets |

## Open ticket decisions settled by default (entry 10)

The plan leaves these open. Each is a recommendation by the orchestrator, adopted under entry 10 on 2026-12-02, and holds unless the owner changes it in the issue. None blocks a ticket.

| Issue | Decision | Default |
|---|---|---|
| all | Python versions | 3.12 and 3.13 in CI for the standard-library tests; the code uses nothing newer than 3.12. The plan says Python 3 only. |
| all | Package layout | Application package `app` and a single entry `python -m app`, taken from the plan's `app`, `web`, `fixtures` and `tests` folders. |
| #2 | Setup and open commands | `python -m app setup` runs the preflight; `python -m app serve` opens the local app. The plan fixes one setup command and a separate open command, not their names. |
| #2 | Address and data directory | `http://127.0.0.1:8770`, changed with `--port`; `--data-dir` default `./data` (git-ignored). The plan asks for an explicit application-owned directory. |
| #2 | Browser tests in CI | CI has no Chrome or Playwright, so CI runs only the standard-library tests and the scaffold adds no browser step; browser tests skip with a reason when Playwright or Chrome is missing. |
| #2 | Executable selection | The `CHROME_PATH` environment variable if set, otherwise the first of `google-chrome`, `chromium` and `chrome` found on `PATH`; the chosen path and version are recorded. |
| #3 | Runner deadlines | 30 seconds for a run and a 5 second grace period before the worker is terminated; the plan asks for monotonic deadlines and a fixed grace period without values. |
| #5 | Request ID format | A caller-generated string of 8 to 64 letters, digits and hyphens. |
| #6 | Review notes | A note is at most 500 characters; the plan asks for a short note. |
| #7 | Network block evidence | Recorded as a blocked-request count in the run and a command output in the release record, with the external network unavailable. |
| none | Licence | MIT, already in the repository (`LICENSE`). No ticket changes it. |
