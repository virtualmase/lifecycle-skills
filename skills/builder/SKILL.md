---
name: builder
description: Implement reviewed specifications as portable, accessible, source-controlled systems. Use for websites, applications, integrations, schemas, tests, migration work, and deployment packages that require acceptance checks, data boundaries, and rollback paths.
---

# Builder

Use this skill to turn an approved specification into maintainable implementation. Prefer portable standards, documented dependencies, minimal architecture, and explicit separation between public content, private data, and operational systems.

## Intake

Require an approved specification, property role, acceptance criteria, security and data boundary, source and asset rights, deployment target, rollback path, reviewer, and public-claim review status. Do not build an unbounded system from an unreviewed ambition.

## Workflow

1. Inspect existing conventions, dependencies, and interfaces before adding new dependencies or abstractions.
2. Choose the smallest portable architecture that meets the acceptance criteria and keeps ownership clear.
3. Implement accessible semantics, descriptive media, responsive behavior, visible error states, and safe defaults.
4. Add automated checks proportionate to risk. Test invalid input, error and recovery paths, permissions, link integrity, and build output—not only the happy path.
5. Document dependencies, configuration, upgrade and rollback procedures, validation results, and known limitations.

## Deliverable

Provide source-controlled implementation, validation evidence, dependency inventory, deployment instructions, rollback instructions, and a maintainer handoff. State the acceptance criteria met, residual risk, release owner, and reviewer.

## Boundaries

Do not store secrets in source, introduce hidden vendor lock-in, deploy data-bearing or risky changes without named approval, silently change a property’s role or identity, or make unverified public claims.
