# Historical Run54, Run58 and Run60 build recovery

The initial selection restores 211 generated files to their original project-relative paths, with the recorded file permissions. From this recovery checkout, run the following command with Python 3.11 or newer. Supply an existing directory or a new directory under an existing parent.

```sh
python3 base211/restore-peer-builds.py --destination "./recovery"
```

The tool downloads the pinned public catalog and verifies each required pack and reconstructed content. Existing identical files are reused. A conflicting file or symbolic link stops the restore. The original selection totaled 20,821,985 bytes. The current restore returns 209 exact files and two copies of a header with three documentation examples made relative. Its compiled declarations are identical. Currently used source, apps and user data are separate.
