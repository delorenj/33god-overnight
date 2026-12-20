# 33GOD nightly marketing refinement

- **Clock:** Candybar `33god-marketing-refinement`, nightly 02:17 America/New_York.
- **Execution:** shared `marketing-site/scripts/refine.py`; no private scheduler or Hermes cron.
- **Declaration:** `.marketing/refinement.json` lists pipeline/Atlas/store sources, front sections and Tour coverage, and check/deploy commands.
- **Editorial context:** `.marketing/PROJECT.md` carries user authority, factual boundaries and incumbent visual identity.
- **State:** XDG state directory `marketing-site/33god/<checkout hash>/`; never commit runtime output.

The daily sweep may ship 1–3 connected refinements or record a reasoned no-change outcome. It reads features/components as leads, not as proof of deployment. Every main front section and every current Tour beat is examined; Impeccable and antislop guide craft and copy. Site changes are committed and pushed, then the driver checks and publishes via the existing live mount and CDN purge. No manual approval loop.

```bash
candybar show 33god-marketing-refinement
candybar history 33god-marketing-refinement -n 5
candybar pause 33god-marketing-refinement
candybar resume 33god-marketing-refinement
```

A full same-day repeat on unchanged successfully examined inputs costs zero tokens. A new local day intentionally permits a fresh design audit. Missing sources, another writer, incomplete work, failed checks or failed deployment remain visible failures rather than consuming the success baseline. Do not add timestamps or runtime logs to source inputs just to wake the model.
