# IT onboarding and handoff

[A device check blocks handoff · regression guide](CONTRIBUTING.md) · [All 10 demos](https://github.com/Vivekp088/Vivekp088/blob/main/docs/case-studies.md)

[**Illustrated case study**](docs/case-study/README.md) · [Open demo](https://vivekp088.github.io/apps/onboarding/)

[Open a ticket](https://vivekp088.github.io/apps/onboarding/) · [Shift Desk](https://vivekp088.github.io/apps/desk/)

A new starter has five approvals and one unresolved asset assignment. Can the next shift see exactly why the handoff stopped?

## Repository layout

- `onboarding/` — Python application and SQLite workflow.
- `tests/` — Python regression tests.
- `web/` — browser application and browser tests; public paths are unchanged.
- `onboard.py` — compatibility entry point for existing CLI commands.
- `.github/` — continuous integration and code ownership.

## Try the browser workflow

1. Open practice data. Select Device and inspect the original failure. Record another fail with a note and check that handoff stays disabled.
2. When the fictional asset is assigned, log a pass with evidence. Record the handoff to another technician and download the notes. History retains both failures.
3. Enter a fictional staff ID and choose a role. Download the staff CSV. In Shift Desk, select **Import staff CSV** to create the staff row. Assign an asset or a ticket. No personal details or technician notes travel in this CSV.

For the equivalent export after the Python walkthrough, run `python3 onboard.py export T1 STAFF-07 support > staff.csv` in a POSIX shell. The CLI checks handoff and role first. Use a fresh output filename. The browser and SQLite store their own histories.

[15 readiness tests](tests/test_onboard.py) · [Two export tests](tests/test_export.py)

Open `web/index.html` to try the standalone browser tool. Run `node --test web/test.cjs` to exercise its data model.

[Portfolio](https://vivekp088.github.io/#onboarding) · [Python application](onboarding/workflow.py) · [15 tests](tests/test_onboard.py)

A local SQLite ticket queue for practicing technician handoffs. Each ticket needs six checks. Only the latest decision for each check determines readiness. Previous exceptions stay in the event history.

### Resolve a blocked ticket

Use Python 3.11+ in a fresh directory with the source files. These are simulated decisions with fictional technician labels.

```sh
python onboard.py new T1 tech-a
python onboard.py check T1 approval pass tech-a "Scope approved"
python onboard.py check T1 account pass tech-a "Test account ready"
python onboard.py check T1 device fail tech-a "Assignment missing"
python onboard.py check T1 mfa pass tech-a "Enrollment verified"
python onboard.py check T1 access pass tech-a "Role confirmed"
python onboard.py check T1 orientation pass tech-a "Walkthrough completed"
python onboard.py show T1
```

At this point the device check blocks handoff. Repeating a different check cannot bypass it.

```sh
python onboard.py check T1 device pass tech-a "Assignment recorded"
python onboard.py handoff T1 tech-b tech-a "All checks reviewed"
python onboard.py show T1
python -m unittest -v
```

The final record shows nine events and no blockers. Handoff closes the ticket against further decisions. A write transaction keeps the recipient and handoff note together. To use a separate database, put `--db another.sqlite` before the subcommand.

No live directory, authentication service or device management platform is connected. Never store passwords or employee information in the practice database.

## Pass evidence to Shift Desk

Open practice data, repair the failed device check and record the handoff. Enter a practice staff ID and the approved role. Review the summary before downloading the JSON. Import it once in [Shift Desk](https://vivekp088.github.io/apps/desk/) when the matching reader is available. CSV remains available for a staff-only transfer.

The compact UTF-8 `staff-handoff/1` record carries the practice mode, source, ticket ID, closing time in Unix milliseconds, staff ID, role and six pass decisions. It excludes free-text notes and technician names. It is an unsigned practice record. A real administrator must verify approvals independently. Never enter credentials.
