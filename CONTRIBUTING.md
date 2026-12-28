# Contributing to IT onboarding

[Setup](README.md) · [Browser checks](web/test.cjs) · [Security](.github/SECURITY.md) · [Illustrated case study](docs/case-study/README.md)

## A device check blocks handoff

Open T1 and attempt handoff while the device check is failing. Record the rejection, then pass the check and retry.

**Expected result** — Closure fails until all six checks pass. The completed ticket must reject a later device edit.

**Regression to try** — Check that the handoff preserves the earlier failure and the correction in order. Compare the exported record with the history before testing a Shift Desk import.

## Reproduce the checks

Run from the repository root after following the setup in the README.

```sh
node --test web/test.cjs
```

On December 28, 2026, at [08f446f](https://github.com/Vivekp088/it-onboarding-simulator/tree/08f446feec1526159ab0da67b99ada6ddf689a50), Node 24.24.0 passed 5 checks with no skips in the browser model suite.

Keep employee names, account identifiers and real device records out of examples.

## Submit a change

Include the smallest synthetic input that demonstrates the problem, the expected and actual outcomes, and a regression test. Record the runtime version and any skipped checks. For UI changes, include a keyboard walkthrough and check the narrow layout. Identify the tested commit separately from the public demo, which may be pinned to an earlier revision.
