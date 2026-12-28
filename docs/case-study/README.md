# IT onboarding

[Open the demo](https://vivekp088.github.io/apps/onboarding/) · [Source revision](https://github.com/Vivekp088/it-onboarding-simulator/tree/19f8c71db9674ec13d446ec11dbe179ebcb1fac0) · [Verification file](https://github.com/Vivekp088/it-onboarding-simulator/blob/19f8c71db9674ec13d446ec11dbe179ebcb1fac0/web/test.cjs)

## Can a technician hand off an account while the device check is still failing?

Preserving failure history gives the next technician the reason for a hold, even after a later check succeeds.

![IT onboarding application, captured on 28 December 2026](screen.jpg)

## How it works

```mermaid
flowchart LR
  N0["Starter record"] --> N1["Six readiness checks"] --> N2["Exception log"] --> N3["Handoff gate"]
```

## Reproduce the observation

Open the practice case. Select Device, record another failure with a note, then correct it and review the history.

The captured case has five of six checks passed. Device remains blocked. The handoff should stay unavailable until every required check passes.

## Scope and limitations

A local readiness decision does not provision an external identity.

The screenshot records the public demo on 28 December 2026. The linked checks cover the source revision. The hosted demo may change independently.

## Build evidence

- [CodeQL](https://github.com/Vivekp088/it-onboarding-simulator/actions/runs/51631421824) · success
- [Policy tests](https://github.com/Vivekp088/it-onboarding-simulator/actions/runs/51631421818) · success
- [Browser model](https://github.com/Vivekp088/it-onboarding-simulator/actions/runs/51631421781) · success
