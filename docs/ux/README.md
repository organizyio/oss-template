# User experience documentation

Use this directory for the experience a person encounters, including
command-line and assistive technology interactions. Projects without a
user-facing surface can omit flow documents.

## Start a journey

1. Describe shared decisions in [DESIGN.md](../../DESIGN.md). Adapt the
   [principles](principles.md) and [components](components.md) to your product.
2. Add a stable requirement ID such as `UX-001` to the feature's `spec.md`.
   Scope IDs to that feature. Link the observable outcome to its flow.
3. Follow the [copy instructions](../spec-kit.md#ux-artifacts) for a flow and
   checklist. Add one row per journey below. Use the [worked example](flows/example-export.md)
   for structure and remove the example when adopting the template.
4. Update the flow, checklist, implementation evidence and status together.
   Link to the existing task list rather than duplicating it here.

## Flow index

| Journey | Status | Requirement | Evidence |
| --- | --- | --- | --- |
| [Export a report](flows/example-export.md) | Proposed | Illustrative UX-001 | No implementation or tests |

## Status vocabulary

| Status | Meaning |
| --- | --- |
| Proposed | Intended behavior awaiting a decision or implementation |
| In development | Work is in progress. Identify usable portions |
| Implemented | Behavior exists in the linked revision. State what was tested |
| Live verified | Named path observed on the stated build and surface. Link the result and list gaps |
| Unavailable | No usable entry point. Explain the restriction |
| Deprecated | Still present or being removed. Give a migration path |

## Organize as the project grows

Add `navigation.md` when several flows share routes, `content.md` for recurring
language, and `states/` for shared state transitions and recovery. Use
`screenshots/<surface>/` for sanitized evidence with informative alt text.
Keep platform differences visible and avoid empty directories. Record
behavioral constraints under the feature's `contracts/` when needed.
