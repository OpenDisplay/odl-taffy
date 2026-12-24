# odl-taffy

`odl-taffy` provides the native Taffy binding used by `odl-layout`. The binding is
an internal interface between the two projects, not a general-purpose Taffy API.
Use `odl-layout` to lay out OpenDisplay Language content.

Wheels target Python 3.11 and later using the stable ABI. Supported release targets
are Linux x86-64 and aarch64 with glibc or musl, Windows x64, and macOS arm64.
Building from source needs Rust and Cargo; the pinned version is in
`rust-toolchain.toml`.

The binding and tests were extracted from `OpenDisplay/odl-layout` revision
`3f29cf8`, under the Apache License 2.0. See `THIRD_PARTY_NOTICES.txt` for the
licenses of compiled dependencies.

## From source

Install Rust with rustup, then run `uv sync --all-extras` and `uv run pytest`.
Run `cargo test --locked` for Rust tests. Regenerate notices after changing the
toolchain or Cargo lockfile with `uv run python scripts/generate_notices.py`.

Pass validated `StyledNode` objects to `compute` in parent-first order, root first.
The measurement callback returns the content size and drawn extent. Each result
contains unrounded root-relative edges, drawn extent and optional cell edges.
Exhausting the work budget returns `None`. Measurement exceptions propagate.

## Releases

Build candidates with candidate.yml. Verify the six wheels and source archive together
with the consuming layout package before approving the hashes. Configure a protected
`pypi` environment and a trusted publisher for release.yml before the first release.
