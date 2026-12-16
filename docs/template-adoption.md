# Adopting this template

Use GitHub's template generation for new repositories. Template generation copies
files; it does not replace names in prose or establish an ongoing synchronization
relationship. Replace README.md, review ownership and license, tailor the local
constitution, and add your language-specific build/test jobs.
Update `CITATION.cff` title, authors, and repository URLs for the new project; do
not retain the template citation or invent a DOI or release date. Review
`DEVELOPMENT.md`, `SUPPORT.md`, and the dev container for product-specific needs.

Existing repositories should adopt individual files through reviewed changes;
preserve their history, licenses, package names, and useful design documents.
Future template changes should arrive as focused pull requests.

The template's CI validates scaffold structure and Spec Kit wiring. It does not
establish product correctness, supported platforms, or release readiness.

## User-facing projects

Adapt [DESIGN.md](../DESIGN.md) and the [UX index](ux/README.md) to your
audience. Remove the fictional example and its index row together. Preserve
existing flow documents. Follow [Spec Kit copy steps](spec-kit.md#ux-artifacts)
for a new journey. Replace the sample feature path with your own before
removing template-specific feature history. Adapt the template scaffold
checks when retiring template-only files.
