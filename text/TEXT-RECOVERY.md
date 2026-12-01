# Run54, Run58 and Run60 historical build text

This recovery set contains selected text, generated sources, configuration evidence and relative links from 15 historical build folders. The ZIP stores a catalog and deduplicated file contents. The object digest checks the distributed bytes. A path template has its own digest, computed after replacing local path prefixes. Relative links are stored as text and created after regular files.

The generated Run58 NIR algebraic source is included verbatim. The archive includes selected build records from Mesa, MoltenVK, SDL, Vulkan and Recoil. Original compiler discovery logs that include private environment history were held locally. The game packages, executables, library targets, previously archived file selections and Finder metadata have separate recovery or retention arrangements.

## Recover into a new directory

Use Python 3.9 or newer. Place `restore-peer-build-text.py` beside `peer-build-text.zip`. Create a new destination beneath an existing directory. The program verifies each selected object before installing the reconstructed files and reports missing path parameters. It preserves recorded file and link modes on a filesystem that supports the corresponding operations.

To inspect a single record without materializing the rest, pass its archive-relative filename through `--only`. The catalog in `manifest.json` lists each path, type, mode, object digest and required parameters. Files with an empty `fields` list and all relative links use the original content bytes.

Run `python3 restore-peer-build-text.py --help` for the available parameters. A typical full local recovery uses:

```sh
python3 restore-peer-build-text.py \
  --archive peer-build-text.zip \
  --destination "$RECOVERY_DIR" \
  --checkout "$RESTORED_CHECKOUT" \
  --home "$RESTORED_HOME" \
  --profile "$PRIVATE_PATH_PROFILE"
```

The restoration destination controls where the recovered tree is written. The specified checkout, home and tool roots control the path spellings inside its recorded contents. Set an individual parameter with `--set "KEY=$LOCAL_LOCATION"`. For the original environment, the project owner retains a private path profile and original file hashes. A different machine can supply its own locations for the retired external workspace, tool prefixes and SPIR-V dependency caches. Documentation-example parameters represent sample paths in upstream header comments. Use the optional `--system-root` to derive conventional platform, developer-tool and package directories from a local base. Supplying this option overrides those conventional entries in a private profile. Explicit `--set` entries take precedence. Use `--only` to recover selected files without supplying parameters used only by other files.

## Historical build use

Treat the recovered Ninja, Make, Meson and CMake files as historical records. They describe the original tools, SDK, dependency versions and source trees. Replacing path prefixes reconstructs the text. It cannot recreate missing inputs, compiler state or retired library targets. For a new build, restore the matching source and dependencies, configure into a separate empty directory and generate new build files. The relative framework and library links resolve only after their independently archived targets are restored at the corresponding locations. This recovery set alone does not establish a full engine build or app execution.
