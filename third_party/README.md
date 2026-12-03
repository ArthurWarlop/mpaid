# Vendored third-party code

Rules from `CLAUDE.md` (rules 6, 8 and 10):

- One directory per project, `third_party/<name>/`, holding **only the detection or identification
  code paths** we need. Watermark-removal, watermark-forging and detector-evasion code is never
  copied, not even for testing.
- Each directory keeps the upstream `LICENSE` (and `NOTICE`, if any) and adds a `VENDORED.md` with
  the upstream URL, the pinned commit hash, the files taken and any local changes.
- Each project has an entry in `registry/repos.yaml` with `usage: vendored`, and its license must be
  compatible with Apache-2.0 before anything is copied.
- Read every setup or build script before running it. Prefer copying plain source files over
  running installers.
- Lint and type checks skip this directory; our wrappers in `src/mpaid/passes/` are fully checked.
