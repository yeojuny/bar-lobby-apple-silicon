# Historical Run54, Run58 and Run60 build recovery

The initial selection restores 211 generated files to their original project-relative paths, with the recorded file permissions. From this recovery checkout, run the following command with Python 3.11 or newer. Supply an existing directory or a new directory under an existing parent.

```sh
python3 base211/restore-peer-builds.py --destination "./recovery"
```

The tool downloads the pinned public catalog and verifies each required pack and reconstructed content. Existing identical files are reused. A conflicting file or symbolic link stops the restore. The original selection totaled 20,821,985 bytes. The current restore returns 209 exact files and two copies of a header with three documentation examples made relative. Its compiled declarations are identical. Currently used source, apps and user data are separate.

## Build text and directory layout

The text recovery set contains 2,919 paths. It includes the full generated Run58 Mesa NIR source. Unpack the selected files into a new scratch directory using the instructions in [the text recovery guide](text/TEXT-RECOVERY.md). The tool accepts recipient-supplied checkout, home, operating-system and dependency locations. The selected input paths and matching file permissions were checked on restoration.

To recreate the empty build directories from the original 15 graphs, run `python3 restore-directories.py --destination "./layout"`. This step preserves graph structure where the file-only restorers do not need to create a directory. Compiler-discovery traces with private environment information and Finder metadata remain outside this backup. See [the Run58 generator record](run58-nir-generation.json) for the pinned sources and tool versions that reproduced the 51,795,848-byte NIR file.

## Native binaries and game archives

Restore the 147 historical native and build inputs using [the native recovery guide](native/NATIVE-RECOVERY.md). The portable restore accepts a new destination. To run the older engines, supply the formal 1.0.3 app for shared dependencies.
