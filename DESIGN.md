# Product design guide

Use this page to record design decisions shared by multiple journeys.
When adopting the template, replace the prompts with decisions for your
product. Preserve any existing design system and link to its source.

## Audience and environment

Who needs to complete which task? Record the supported surfaces, input
methods, language needs, network limits and trust boundaries. Identify
where the same task behaves differently across surfaces.

## Interaction and visual language

Describe how users recognize their current state, choose a primary action,
back out and recover. Document hierarchy, spacing, typography, color roles,
focus indicators and motion preferences where relevant. For command-line
tools, describe output order, exit status, prompts and noninteractive use.

## Shared decisions

Record a decision, why it matters, which surfaces it affects and how to
verify it. For example, a destructive action may need a specific verb and
a preview of the affected records. Explain the cost of interruption and
what remains recoverable.

Start with the [UX guide](docs/ux/README.md), [principles](docs/ux/principles.md)
and [component inventory](docs/ux/components.md). Keep feature-specific
acceptance criteria in the corresponding [Spec Kit packet](docs/spec-kit.md).
