# BAR historical source downloads

This recovery point records 48 source archives for the October Lobby engine packaging work and Runs 90, 91, 92, 94 and 95. It uses the official source hosts and pinned commit IDs. Each manifest entry records the original project-relative path, archive URL, size, SHA-256 and permissions. The original compressed bytes are verified before each archive becomes available at its expected path.

Run the helper from this recovery checkout with Python 3.11 or newer and curl. To verify recovery in a fresh directory, use:

```sh
python3 restore-source-downloads.py --destination "./verify recovery"
```

For a historical build recipe, use the project's root directory as the destination. Add `--only` with an exact relative path from the manifest to retrieve just one archive. The option can be repeated. Existing matching files are reused. A conflicting file or symlink stops recovery. The helper downloads archives and leaves extraction to the original build recipe.

Only these historical source downloads are covered. The project patches, source trees, installed dependencies and application bundles have their own locations. The remote servers must still offer the archived bytes. A change to an upstream archive is reported as a checksum failure.
