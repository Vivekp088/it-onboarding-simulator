# IT support & onboarding simulator

[Portfolio](https://vivekp088.github.io/#onboarding) · [Python application](onboard.py) · [15 tests](test_onboard.py)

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
