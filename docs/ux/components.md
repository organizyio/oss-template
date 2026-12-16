# Reusable components

Document recurring behavior once and link to it from each flow. Use the
product's actual component names and implementation references. The rows
below illustrate how a team might document shared controls.

| Pattern | Interaction contract | Review question |
| --- | --- | --- |
| Primary action | Name the verb and object. Expose an accessible name | Can a user predict the result before activating it? |
| Pending state | Describe progress, repeated input and cancellation | What happens after two rapid activations? |
| Result | Identify the outcome and available next action | Does success require a confirmed result? |
| Error | Say what failed, what was preserved and how to retry | Can the user recover without exposing sensitive data? |
| Navigation | Specify destination, retained state and focus | Can users return without losing their work? |

For each implemented component, add its code reference, supported variants,
exact labels and platform-specific behavior. Link to the relevant
[flow](README.md#flow-index) and test coverage.
