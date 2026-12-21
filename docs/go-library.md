# Start a Go library

Use this once in a fresh checkout created from the template. It requires
Python 3.11+, Make and Go 1.26+ with race detector support. Commit or protect
any existing work first. Run from the repository root, replacing the sample
module and package with the public import path and Go identifier you will own.

```sh
python3 scripts/init_go_library.py github.com/organizyio/example-lib examplelib
make check
make go-check
go run ./examples/basic
```

The example prints `42`. Run `make go-bench` to measure error classification
and `make go-fuzz` for a ten-second fuzz session. Keep any discovered regression
inputs under `testdata/fuzz/`. The generator accepts plain GitHub module paths
for an initial v0 or v1 release and lowercase alphanumeric package names starting
with a letter. It rejects output collisions and symlinked destination directories.
If generation is interrupted, inspect the untracked files before retrying.

## Before the first release

1. Replace the sample answer, error types, tests and client with a documented
   public contract. Keep implementation details under `internal/`. Test both
   success and failure paths. Keep external dependencies out of ordinary tests.
2. Review the generated module path, minimum Go version, module dependencies,
   license, changelog, owner and support contacts. Retain the upstream MIT notice.
3. Run `go mod tidy`, review its diff and rerun both Make checks. The Go workflow
   runs formatting, vet, coverage with race detection and a tagged client test.
   In an uninitialized checkout it tests the generator on a disposable module.
4. Verify the intended tag and module path together. Document breaking changes
   and migration steps. Choose maintainers and release permissions before adding
   publication automation. No tag, release or registry operation runs here.

## Maintenance

The optional starter consolidates the earlier Go template's package layout,
error wrapping, examples, integration checks, fuzzing and benchmarking. Shared
community files and Spec Kit stay at the root. The old repository's local agent
settings, generic branch rules, placeholder release jobs and compiled executable
are excluded. Adopters may remove the starter source, initializer, generator
test and planning artifacts once initialized. Keep the generated Make fragment,
the Go workflow and license notice. Update the attribution link to the generated
notice if you remove the source. Projects using other languages may remove the
Go workflow and starter files entirely.
