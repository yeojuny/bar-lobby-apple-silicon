# Historical Run54, Run58 and Run60 build recovery

The initial selection restores 211 generated files to their original project-relative paths, including the original bytes and file permissions. From this recovery checkout, run the following command with Python 3.11 or newer. Supply an existing directory or a new directory under an existing parent.

```sh
python3 base211/restore-peer-builds.py --destination "/path/to/recovery"
```

The tool downloads the pinned public catalog and verifies each required pack and reconstructed content. Existing identical files are reused. A conflicting file or symbolic link stops the restore. This initial selection covers 20,821,985 bytes of the historical build directories. Currently used source, apps and user data are separate.
