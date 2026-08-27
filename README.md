# Lifecycle Skills

**Lifecycle Skills** is an open collection of small, evidence-led operating guides for turning an idea into a maintainable public resource without confusing automation with authority. It is maintained by [virtualmase](https://github.com/virtualmase) for builders, researchers, community stewards, and maintainers who want useful work to remain inspectable as it grows.

> Build in small, reviewable steps. Preserve evidence. Keep people accountable for consequential decisions.

## What Is Here

| Skill | Use it when | Core output |
|---|---|---|
| [Prototype](skills/prototype/SKILL.md) | A concept needs a small, reversible test before a full build. | Experiment brief, prototype, observation log, and handoff decision. |
| [Builder](skills/builder/SKILL.md) | A reviewed specification needs portable implementation. | Tested source, acceptance evidence, deployment notes, and rollback path. |
| [Sweeper](skills/sweeper/SKILL.md) | A property needs safe cleanup, archival, or dependency debt reduction. | Inventory, dry-run plan, approval record, and verification report. |
| [Grower](skills/grower/SKILL.md) | A useful public asset needs ethical discovery and community participation. | Channel plan, transparent copy, learning record, and next experiment. |
| [Maintainer](skills/maintainer/SKILL.md) | A released property needs triage, integrity checks, and accountable upkeep. | Release review, changelog, validation evidence, and risk backlog. |
| [UX/UI/CX Market Intelligence](skills/ux-ui-cx-market-intelligence/SKILL.md) | A digital experience needs evidence-led research and measured improvement. | Market-research brief, improvement cards, validation plan, and decision record. |

The skills work as a **cycle**, not a maturity ladder. A team may prototype, build, maintain, grow, sweep, and return to research in any order that the evidence warrants.

## Quick Start

Read the skill that matches the immediate decision. Keep its output in a version-controlled project folder, use stable internal identifiers where a project has a provenance registry, and request accountable review before any production, publication, outreach, pricing, data-collection, or irreversible change.

```text
question → reversible prototype → reviewed build → maintained release
           ↑                                  ↓
     research and feedback ← grow / sweep ← learning
```

The UX/UI/CX skill includes a standard-library validation tool for reusable research ledgers:

```bash
python3 scripts/validate_evidence_ledger.py examples/valid-ux-research-ledger.json
```

## Principles

| Principle | In practice |
|---|---|
| Evidence before assertion | Separate direct observations, interpretations, proposed actions, and verified outcomes. Cite external sources with URLs and dates. |
| Reversible by default | Start with a bounded test, a clear owner, success and guardrail measures, and a rollback path. |
| Human approval for consequential action | Do not let a skill publish, deploy, send outreach, spend, contract, change policy, or access sensitive data without explicit accountable approval. |
| Privacy and dignity | Collect only necessary information, protect personal data, and do not publish private research material or credentials. |
| Accessible and durable work | Treat accessibility, clear language, error recovery, and maintenance as core quality—not final-stage polish. |
| Community value over extraction | Offer original, accurate, reusable material; welcome correction; do not use deceptive engagement, link schemes, fabricated testimonials, or undisclosed mass outreach. |

## Repository Layout

```text
skills/       Standalone skill packages, each with a SKILL.md entry point.
scripts/      Portable validation utilities with no third-party runtime dependencies.
examples/     Synthetic, safe example records used to demonstrate and test the utilities.
```

## Contribution and Safety

Contributions are welcome when they improve clarity, evidence quality, accessibility, or portability. Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request. Do not place secrets, personal data, raw customer material, credentials, or sensitive security details in an issue, example, or pull request. Report potential vulnerabilities under [SECURITY.md](SECURITY.md).

This repository provides process guidance and local utilities, not legal, security, safety, medical, financial, or compliance certification. Each adopter remains responsible for their own context, approvals, testing, and obligations.

## License

The repository is available under the [MIT License](LICENSE).
