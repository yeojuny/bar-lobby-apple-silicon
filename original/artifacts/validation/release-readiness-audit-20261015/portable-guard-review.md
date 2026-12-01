# Repository-local existing guard review

The narrow portability correction closes the identified external-workspace dependency in both launcher packaging configs. No new validation implementation was introduced.

Reviewed hashes:

| File under `sources/bar-lobby` | SHA-256 |
|---|---|
| `forge.config.cjs` | `f2eeafd0cbe7c54d74db6a6f52a9e90e69b65a45e632392457317ed39048f677` |
| `electron-builder.ts` | `c716b8a8eecbc9415647781c7716ff58d42a2bf4dc0fd0b3b7cc2b5ca4b43576` |
| `tools/verify-macos-luaui-contract.mjs` | `9dd51c147a4c3aba941a1718715a75fc0d6d0b80140d080ca75dd533aa81ba6b` |

The copied guard independently hashes identically to the workspace original and imports only Node built-ins. Forge resolves it inside its own project, selects `BAR_BUNDLED_ASSETS_PATH` when provided, and passes that tree's overlay path explicitly. BeforePack continues to validate the complete pinned assets lock and then passes that validated overlay path to the repository-local guard. Neither caller relies on the copied guard's historical no-argument default. The builder config follows its existing project-working-directory convention used by the normal npm scripts.

The earlier notice/filter/engine-pin/DMG logic is unchanged by this diff. Child guard errors still fail packaging; a missing tool, invalid overlay or guard execution error cannot silently succeed. The original configs and copy receipt remain under `launcher-build/portable-existing-guard`.

The exported launcher must include this copied file and document running the existing npm scripts from the launcher project directory with the pinned external assets and lock. This closes one concrete portability issue; it does not turn the separate historical native reference recipes into clean-machine rebuild scripts. No build or guard execution was performed by this reviewer.
