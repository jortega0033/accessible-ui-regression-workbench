# Implementer map

Status: **only the scaffold exists (module files and stubs), no product behaviour.** This page maps the boundaries that [PROJECT-PLAN.md](PROJECT-PLAN.md) requires onto a module layout so that parallel tickets do not collide. It adds no requirement; the plan wins where they differ. The names are the orchestrator's proposal, fixed by the scaffold; a ticket that changes one corrects this page in the same pull request.

## Planned module map

| Boundary | Module | Owns | Parent ticket |
|---|---|---|---|
| Manifest and catalog | `app/manifest.py` | Fixture manifest schema, validation, catalog caps, canonical hashing, asset digest and contract hash | #2 |
| Measurement profile | `app/profile.py` | Setup preflight, Chrome and Playwright versions, profile fields and equality | #2 |
| Browser runner | `app/runner.py` | Bounded Playwright worker, fresh context per viewport, request blocking, deadlines, typed errors | #2 (first trace), #3 |
| Checks | `app/checks.py` | FWD, REV, NAME and OVER evidence rows, outcomes, bounded diagnostics | #3 (FWD, REV), #4 (NAME, OVER) |
| Storage | `app/store.py` | SQLite schema, run lifecycle, request IDs, startup lock, baselines, reviews, atomic final write | #2, #3, #5 |
| Comparison | `app/compare.py` | Row differences, incomparable profiles, baseline revisions | #5 |
| Reports | `app/reports.py` | Deterministic JSON and standalone HTML export, safe escaping, size cap | #6 |
| HTTP | `app/server.py` | Loopback bind, same-origin guard, routes, fixed asset map | #2, #5, #6 |
| Browser assets | `web/` | Fixture selection, run status, evidence panel, comparison, manual review | #6 |
| Fixtures | `fixtures/` | Original Contact Card v1 and v2, named-control, missing-marker and external-request fixtures | #2, #3, #4 |
| Test oracle | `tests/expected.py` | Hard-coded fixture table of the plan as independent values | #2 to #7 |

Dependency direction: `server` depends on `store`, `compare`, `reports` and `runner`; `runner` on `checks`, `manifest` and `profile`; `compare` on `store`; `reports` on `compare`. `manifest` imports nothing from the package. `tests/expected.py` imports nothing from the package.

## Freeze points

Parallel tickets rely on these shapes. A ticket that changes a frozen shape updates this page and every dependent ticket in the same pull request.

- **Fixture manifest, measurement profile, run, evidence row, baseline and manual review records**, with the catalog caps: ticket #2 writes them down here before #3 and #4 start in parallel.
- **Browser adapter and evidence contract**: #2 documents them so #3 (focus paths) and #4 (name and overflow) share one runner interface.
- **Comparison and export schema version 1**: #5 and #6 document them before #7 exports the demonstration reports.

## What is verified where

Standard-library tests run locally and in CI on Linux; browser tests need the locally installed Chrome and Python Playwright and run locally only, skipped with a stated reason where they are missing. UI checks are manual in Chrome unless a ticket states a headless run.
