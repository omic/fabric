# Release notes

## 0.3.2

- The README and the hints `fabricdb brain` and `fabricdb doctor` print name `fabricdb` commands. 0.3.1 told new users to run `attest brain install`, which only the `attestdb` compatibility package installs.
- Help and usage text name the `fabricdb`, `fabricdb-mcp`, `fabricdb-mcp-http`, `fabricdb-brain` and `fabricdb-manager` programs instead of their `attest*` names.
- `fabricdb-py` is versioned 0.3.2 with the release and is unchanged; `fabricdb` still accepts `fabricdb-py` 0.3.1.

## attestdb 0.3.2

- `python -m attestdb.<module>` gives the module its program name, so a module that reads its command line (`python -m attestdb.onboarding`) no longer fails with a `TypeError`. Only the `attestdb` compatibility package changes; `fabricdb` stays 0.3.1.

## 0.3.1

Fixes upgrades from attestdb 0.2, found in review of 0.3.0 (yanked). `fabricdb-py` moves to 0.3.1 with it, unchanged.

- `import attestdb` and the `attest*` commands now ship in the `attestdb` 0.3.1 package (source in `compat/attestdb`), which depends on `fabricdb`. In 0.3.0 the `fabricdb` wheel carried them, so upgrading or uninstalling `attestdb` 0.2, which lists the same files, deleted them.
- `python -m attestdb.<module>`, which 0.2 wrote into MCP client configs, runs the `fabricdb` module again.
- A store migrated with `fabricdb migrate-store` and opened by its old `.attest` path finds its sidecars (vector index, audit chain, security policy, aliases) at their new `.fab` names. Before, it opened without them and without an error.
- Restoring an `.attest` snapshot to a `.fab` path restores the store, not an empty one.
- `AttestDB`, `AttestError` and the `attest*` commands warn that they are renamed. `fabricdb-mcp install` writes `fabricdb-mcp` into new configs and still finds hooks written by `attest-mcp`.
- `migrate-store` works without `fcntl` (Windows) and puts back the files it already renamed if one rename fails.
- The MCP server is named `fabric`; `FABRIC_MCP_PROFILE` is read before `ATTEST_MCP_PROFILE`. Messages no longer suggest `pip install fabricdb-enterprise`, which is not on PyPI.

## 0.3.0

- Renamed: the package is now `fabricdb` (`pip install fabricdb`, `import fabricdb`), the native wheel `fabricdb-py`, the Rust crates `fabricdb-core`, `fabricdb-store` and `fabricdb-migrate`, and the CLI `fabricdb`. `FabricDB` and `FabricError` replace `AttestDB` and `AttestError`.
- New stores are `<name>.fab`. Existing `<name>.attest` stores open where they are, with their own lock and sidecar names; `fabricdb migrate-store <name>` renames one to `.fab`. If both `<name>.fab` and `<name>.attest` exist, opening `<name>` is refused.
- MCP tools are `fabric_*`; calls to their old `attest_*` names are still answered.
- Kept for one release, with deprecation warnings: `import attestdb` (the same modules as `fabricdb`), `AttestDB`, `AttestError`, the `attest*` commands and the `attest_*` tool names.

Also in this release (unreleased 0.2.3):


- Export the same versioned AutoCompany onboarding kit from installed OSS and Enterprise packages, with deterministic archives and per-file integrity receipts.
- Refresh the Fabric catalog for merged Engineering investigations and Compliance plan-review workflows, keeping deployment and live-integration gates explicit.
- Preserve setup defaults: local private workspace, paused automation, and no implicit service connection or external action.

## 0.2.2

- Organize the application roadmap as Fabric reference implementations with explicit readiness labels.
- Add synthetic, offline Software Engineering and Sales and Marketing examples with real database tests and human-review gates.
- Add the portable AutoCompany setup skill, a private workspace preparation script, and guided onboarding documentation. Setup starts paused; it does not provision a running company.
- Store and recall Brain memories with long subjects safely within LMDB key limits, and match subjects with surrounding spaces consistently.

The examples and setup kit make no live model calls. Separate private applications, enterprise features, models, training data, and private connectors are not included in this update.

## 0.2.1

- Restore five local brain memory tools, test real MCP client sessions across server restarts, and preserve client settings during install/uninstall.
- Configure Codex through TOML, remove its obsolete Fabric notify hook, and stop installing unavailable lifecycle hooks.
- Keep MCP startup local rather than enabling paid embeddings merely because an API key is present.
- Add a synthetic compliance evidence example, application architecture diagrams, and a readiness-labelled reference roadmap.
- Avoid rewriting unchanged embedding indexes; persist caller-supplied embedding model labels.
- Mark canonical `interacts_with` relationships as symmetric, including claims ingested using `interacts`.
- Declare the HTTP and fuzzy-matching dependencies used by the public API.
- Correct package versions and Apache-2.0 metadata; include the license in native distributions.
- Provide a native source distribution for Python environments without a matching wheel.
- Remove calibration hooks that depended on unavailable private modules, their integration tests, and unused evaluation generators.
- Run standalone tests and artifact checks privately; remove automatic public CI and publication.

The release starts from the public 0.2.0 tree. It contains no newly exported private implementation. Optional integrations already present in that public tree may still require separately installed components.
