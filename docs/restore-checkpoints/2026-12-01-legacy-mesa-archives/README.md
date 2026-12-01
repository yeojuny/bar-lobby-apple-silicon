# Historical Mesa upstream archive recovery

This checkpoint records two upstream Mesa compressed archives retained during the September Run90 and Run92 preparations. Both were downloaded again anonymously from their original freedesktop.org GitLab endpoints. The entire downloaded streams matched the local archive sizes and SHA-256 values in the manifest.

- Run90 used Mesa `be1a74eb82898abf4e2a9490659dbbff6bc08646` to prepare the development stack. The historical preparation recipe reads `source-lock.json`, downloads the archive if absent, and extracts it before applying local patches.
- Run92 used Mesa `590bf21d918c86908d96d1f4590ecd25b9657171` during the next stack intake. The original download and extraction logs and `source-prepared.json` retain its provenance and preparation path.

These original compressed streams contain upstream source. The preparation inputs, port-specific patches, reports, active source and build directories, and release artifacts remain in the project. The Run95 archive is outside this selection.

To recover a compressed archive into a new scratch destination, download `manifest.json` and `restore-archives.py` from this checkpoint and run:

```sh
python3 restore-archives.py --destination /path/to/new/scratch --name run90-mesa
python3 restore-archives.py --destination /path/to/new/scratch --name run92-mesa
```

Omit `--name` to recover both. The script verifies the entire compressed stream before installing a file and refuses to overwrite any existing destination. Each archive is restored at its recorded project-relative path inside the destination. Compare the recovered file in scratch before returning it to a historical preparation path.
