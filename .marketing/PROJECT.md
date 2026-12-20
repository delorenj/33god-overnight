# 33GOD marketing refinement

## Authority and identity

Jarad authorized this nightly pass on 20 December 2026: improve marketability, depth, copy and craft; commit, push and deploy without asking. Preserve the established illustrated night-city and warm morning sections, Newsreader/Atkinson typography, token palette, building companion and phone-first layouts. This is refinement, not a nightly redesign. The platform is **In Development** and noindex. Real standalone store products are distinct from platform availability. No spending, client messages, price/credential/permission changes or fabricated results are authorized.

The site owner is this repository (`delorenj/33god-overnight`), checked out at `~/code/33GOD/marketing/site`. Content lives in its `site/` directory. It was extracted from `33god-platform/overnight` on 20 December 2026; that old path is historical, not a fallback writer. Atlas and pipeline repositories are read-only inputs to this pass. Do not implement their features to make a marketing claim true.

## Each pass

1. Examine changed pipeline features, Atlas component records and the pipeline changelog. A record is evidence of a component, not proof it is deployed: confirm any changed claim in the owning source, release or runtime receipt. Distinguish planned, implemented, preview, internal testing and on-sale.
2. Read the shared content manifest and sweep every main front section: hero; PJangler; Gateway; HeyMa; standalone store shelf; Flume; Holocene Auto; organization band; noticeboard; counts; briefing form; footer. Check the path between sections, main CTA, Tour and demo links.
3. Sweep **all** Tour beats (discover the current list from `manifest.json`, not a fixed count). Include arrival/thesis, counts, org, bus, self-hosted loop, clock/archive, agents' desk, project/workforce/ticket/skills/model components, voice/transcripts/speakers, judgments, in-car view, staff and final ask. Check flow and film/list deep links; a front-page improvement should have a meaningful route to the relevant depth.
4. Ask what a visitor can now understand, see or do that the page undersells. Prefer concrete before/after explanations, proof with honest labels, clearer discovery and stronger component descriptions. A new section is earned by a distinct visitor question, not by a new registry row alone. Add one to three connected improvements at most. A reasoned no-change outcome after the full sweep is valid.
5. Apply `impeccable` with its targeted polish/clarify/delight/adapt playbook, plus `antislop`, `antislop-copywriting`, `antislop-ui` and `antislop-human`. Use source-backed specifics rather than superlatives or generic AI slogans. Delight should explain or reward the journey; no pop-ups, forced motion, fake activity or new infinite animation.
6. Return a bounded edit plan and full audited-section list through the shared runner's completion protocol. The scheduled model is the editor, not a shell operator: do not run tools, checks, commits, or deployment inside its turn. Do not weaken budgets or factual checks to accommodate a rewrite. If the prepared evidence cannot support a change, keep that claim unchanged and explain the limitation.
7. The driver applies only exact site-local edits, runs `.marketing/check.py`, commits explicit owned paths, pushes main and runs the configured deploy command. The check wrapper selects the mise-managed Python when system Python lacks pytest. nginx serves the canonical main checkout read-only, so main edits reach the origin immediately and `./purge-cdn.sh` refreshes cached assets. Never point the live container at a worktree. The driver checks the affected live page and Tour and stores the outcome. For a human-led layout change, use one focused desktop/mobile/reduced-motion browser check; scheduled edits remain bounded by the plan validator. No review/approval loop or extra proof bundle.

## Content contracts

- All ordinary front/Tour words are in `site/manifest.json`. Keep the index/tour head metadata aligned with their records when those change.
- The manifest and `score.json` agree on Tour beat order. A generic `department.card` is the existing path to a new component exhibit; use it rather than cloning a bespoke renderer.
- Counts have source commands and dates in `_counts`; recount and re-date only figures actually measured. Do not replace a dated real number with an estimate or current date. Staged transcript, building activity and demos stay labelled as illustrations.
- Store shelf availability, price and URL come from the AutomaticAI store catalog. This pass can improve presentation, not change the store's offers. Forms use the existing `forms.js` and `/_forms/briefing` owner interface.
- Maintain working controls, visible keyboard focus, readable contrast, 44px phone controls, no sideways overflow, and reduced-motion final states. Do not add a new dependency for a small effect.
- Surprise-and-delight already exists in `tower.js`, `sky.js`, section titles and closing-window sign-up. Prefer improving those coherent moments over adding unrelated ornaments.

## Operations

Candybar `33god-marketing-refinement` is the only clock: 02:17 America/New_York nightly. The reusable `marketing-site` skill owns execution, source snapshots, state lock, daily gate and metering; this repository owns declarations and the editorial context above. Runtime state and logs stay outside Git under the runner's XDG state directory. Stop/resume with `candybar pause|resume 33god-marketing-refinement`; inspect with `candybar show` and `candybar history`. Do not add a timer or a Hermes internal recurring job.
