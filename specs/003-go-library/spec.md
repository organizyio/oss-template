# Optional Go library starter

A maintainer creating a Go library can render a working module into a fresh
template checkout with a GitHub module path and a Go package name. Other
projects keep the existing Python and Make baseline.

## Acceptance

- Invalid names, traversal and existing output paths fail before content changes.
- A generated module has no dependency on the source template or third-party modules.
- Formatting, vet, race tests, integration tests, examples, fuzz seeds and
  benchmarks run against the rendered module.
- Keep the original MIT notice. Do not ship local settings, automated publishing
  credentials or a release workflow that assumes a versioning policy.
