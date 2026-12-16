# Export a report

**Proposed** · Illustrative UX-001 · Example only

This fictional browser flow demonstrates the [flow template](../../../.specify/templates/ux-flow-template.md).
It makes no claim about functionality in this repository.

## Goal and entry

A report owner with export permission chooses **Export CSV** on a filtered
report. The exported rows must match the filters visible at submission.

## Journey

| State | Action or event | Result |
| --- | --- | --- |
| Ready | Choose Export CSV | Show “Preparing CSV…” and disable duplicate submissions |
| Preparing | Choose Cancel export | Return to the filtered report with focus on Export CSV |
| Preparing | File becomes available | Announce “CSV ready” and expose Download CSV |
| Failed | Choose Retry export | Submit once using the retained filters |

## Failure and recovery

If permission expires, show “Export access expired. Request access to try
again.” Remove the download action. Ignore a late success after cancellation.
Only announce success once the file is available.

## Acceptance and evidence

For UX-001, use a synthetic three-row report filtered to two rows. Confirm
that the downloaded file has exactly those two records. Repeat with keyboard
input and verify focus after cancellation. No verification has been run.
Replace this example with a real flow and link its feature checklist.
