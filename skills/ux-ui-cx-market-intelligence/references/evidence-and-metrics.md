# Evidence and Metrics Reference

## Evidence Hierarchy

Use the strongest available evidence for the decision at hand. Combine sources when possible; do not average unrelated signals into a false conclusion.

| Tier | Evidence | Appropriate use | Limitations |
|---|---|---|---|
| 1 | Direct target-user task testing, accessibility evaluation, controlled or staged outcome data | Validate task and design hypotheses | May be small, slow, context-specific, or unavailable. |
| 2 | Authorized owned product analytics, search terms, support themes, conversion path data, feedback data | Identify patterns and measure changes | Shows behavior more reliably than motivation; protect privacy and assess instrumentation quality. |
| 3 | Documented competitor/product observations, public release notes, public help flows, app-store information | Generate comparators and hypotheses | Cannot establish competitor performance, intent, internal economics, or causal effect. |
| 4 | Established standards, government guidance, peer-reviewed research, credible industry research | Set baseline expectations and inform methods | Must be applied to the current audience, task, and product context. |
| 5 | Expert review, heuristic assessment, stakeholder view, AI-assisted synthesis | Find risks, frame questions, and triage | Not sufficient alone to claim customer impact or product success. |

Record source dates and expire evidence when a product, market, standard, audience, or journey has materially changed. Treat search-result snippets, anonymous posts, and unattributed “best practices” as leads, not decision evidence.

## Metrics Selection

Define one primary success metric and one or more guardrails before a test or major change. Do not select a metric only because it is easy to collect.

| Journey stage | Primary measures | Useful guardrails |
|---|---|---|
| Discovery | Qualified entry, message comprehension, relevant next-step rate | Accessibility errors, bounce/exit context, misleading expectations |
| Evaluation | Key-information findability, task completion, time/effort, trust comprehension | Support contacts, invalid form attempts, content misunderstanding |
| Conversion | Completed intended action, successful form completion, qualified conversion | Error rate, abandonment after data entry, accessibility and performance regressions |
| Onboarding | Activation task completion, time to first value, return after first use | Confusion themes, setup errors, unwanted notifications |
| Ongoing use | Successful recurring task completion, feature adoption where relevant | Error/recovery burden, performance, support volume, accessibility regressions |
| Support and retention | Resolution quality, customer effort, retention indicators where applicable | Reopened issues, escalation, privacy and trust concerns |

A metric must include a definition, formula or event source, audience/segment, baseline period, observation window, owner, and known instrumentation limits. Segment results only when the segment is meaningful, privacy-safe, and adequately supported by data.

## Accessibility and Inclusion

Use [WCAG 2.2](https://www.w3.org/WAI/standards-guidelines/wcag/) as a current technical reference for web content accessibility. Its principles are perceivable, operable, understandable, and robust. Check the specific applicable success criteria; do not claim conformance from a design review or automated scan alone. [1]

Pair automated checks with manual interaction tests and, where possible, testing with people who use assistive technologies. Review keyboard operation, focus order and visibility, semantic structure, text alternatives, labels and instructions, error identification/recovery, target size, contrast, zoom/reflow, motion, and plain-language comprehension.

## Market-Data Integrity

Respect source terms, robots directives, rate limits, paywalls, copyrights, and user privacy. Do not scrape or automate access to data that is not clearly permitted. Do not collect a competitor’s personal data, attempt login bypass, or use deceptive accounts.

When an external source is time-sensitive, cite its date and retrieve it freshly. When a factual market claim matters to a decision, corroborate it with primary or independent sources. Preserve the original URL and a concise observation; do not copy more material than needed.

## Minimum Confidence Statement

End each recommendation with one of the following statements:

| Confidence | Meaning |
|---|---|
| High | Multiple relevant, recent sources or direct user/outcome evidence support the hypothesis; key limitation is stated. |
| Moderate | Relevant evidence supports the hypothesis, but validation in the target context remains necessary. |
| Low | The proposal is exploratory, mostly based on analogy, weak signals, or expert review; do not implement broadly without validation. |

## References

[1]: https://www.w3.org/WAI/standards-guidelines/wcag/ "W3C Web Content Accessibility Guidelines (WCAG) 2 Overview"
