# Contributing to Lifecycle Skills

Thank you for improving material that other teams may rely on. Good contributions make a skill more accurate, accessible, portable, testable, or useful in a real decision. They do not add unverified claims, hidden automation, private data, or unnecessary complexity.

## Before You Contribute

Open an issue or discussion for a material new skill, workflow change, or nontrivial utility. Describe the problem, intended user, concrete example, evidence or source basis, constraints, and how the change will be evaluated. Small corrections, broken-link fixes, and clarifications may be proposed directly in a pull request.

Use a focused branch and pull request. Explain both **what** changes and **why** it helps a user. Keep unrelated formatting or refactoring out of the same change.

## Skill Requirements

Each skill must have a `SKILL.md` file with YAML frontmatter containing a clear `name` and `description`. The description must say what the skill does and when it should be used. Keep the entry point concise; place detailed, optional material in a `references/` directory and copyable output structures in `templates/`.

Use imperative language. State inputs, outputs, success checks, limitations, accountable roles, and boundaries. Distinguish observation, interpretation, recommendation, and verified result. Do not make a skill capable of publishing, deploying, sending outreach, spending money, changing accounts, collecting sensitive data, or taking other consequential external action without an explicit approval gate.

## Quality Checks

Before opening a pull request, verify that every referenced local path exists, Markdown links work, JSON files parse, examples are synthetic or explicitly authorized, and all included scripts run from a clean checkout with documented dependencies. For the UX/UI/CX evidence-ledger example, run:

```bash
python3 scripts/validate_evidence_ledger.py examples/valid-ux-research-ledger.json
```

Add a representative valid example when introducing a validator or structured format. Add a deliberately invalid fixture or documented failure example when the error behavior is non-obvious.

## Sources, Privacy, and Public Claims

Cite external factual claims with an original URL and access date. Use sources within their terms and do not bypass paywalls, robots directives, rate limits, authentication, or access controls. Do not include API keys, tokens, passwords, credentials, customer data, personal information, raw support conversations, or security-sensitive material in public content.

Do not claim outcomes, conformity, rankings, performance, customer approval, or market facts that have not been observed and supported. Suggestions inferred from a comparator or heuristic must be labeled as hypotheses to validate in the target context.

## Community Standard

Be constructive, specific, and respectful. Welcome corrections and alternative evidence. Do not harass, discriminate, misrepresent affiliation, impersonate people, manipulate community metrics, or use contributions for deceptive promotion. Material breaches may be closed or removed to protect contributors and users.

## Security Reports

Do not disclose potential vulnerabilities in a public issue, pull request, example, or discussion. Follow [SECURITY.md](SECURITY.md) instead.
