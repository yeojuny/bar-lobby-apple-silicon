# BAR launcher dependency recovery

This archive restores the launcher's historical `node_modules` tree. It contains the pinned macOS ARM64 Electron distribution, native modules and the manually installed macOS ARM64 `7za` executable. The archive records file contents, permissions and link targets. The archive ownership is portable and extraction uses the receiving account.

Use Python 3.13 or newer on macOS. Obtain the files from this recovery commit, including each `dependencies-part-*.bin` listed in `manifest.json`. Run the helper with the launcher checkout as the destination:

```sh
python3 restore-launcher-dependencies.py --destination "./bar-lobby"
```

For verification, substitute a fresh directory, for example `"./restore check"`. An existing `node_modules` causes the helper to stop. The helper checks all part hashes and the combined archive hash, restores into a temporary directory and places the result only after the archive checks pass.

One upstream package configuration file is retrieved directly from its pinned GitHub commit. The helper verifies its hash and restores its recorded permissions. The upstream pin requires a network connection. The regular Electron download and npm installation workflow can independently obtain packages for a newer build.
