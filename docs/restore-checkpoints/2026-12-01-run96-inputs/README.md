# Run96 historical input restoration

Run96 compared three changes on isolated Run95 Mesa, MoltenVK and Vulkan Headers inputs. The combination stayed unpromoted. The historical Run96 Mesa and MoltenVK build graphs reference this tree. Current build graphs use other paths.

This checkpoint reconstructs 20,233 source leaves without copying whole source trees into GitHub. The 20,159 matching files and links use the three retained, hash-checked Run66 source trees. Of the 74 historical differences, 70 use unchanged bytes from the pinned November 4 checkpoint and four MoltenVK files are stored here. Six Finder metadata files and all Markdown are retained in the original local tree. The reconstruction records source bytes, file modes and link targets. File timestamps are not part of this archive.

To restore, download this file, restore-run96.py and layout.json.gz from this checkpoint. Run restore-run96.py with --workspace pointing at the project root, --destination pointing at a new scratch directory and --checkpoint-url pointing at the pinned raw GitHub URL for this checkpoint. The script verifies every file against the layout and downloads referenced old packs and new payloads on demand. A hash mismatch in the retained source requires the matching canonical source to be restored first. The scratch tree can then be compared against any still-sparse historical path before restoring it in place.

The initial Run96 integration, later measurements and Chobby performance-gate failure are recorded in the local Run96 reports. This checkpoint preserves source inputs and source differences, not a new build or a rerun of the historical comparison.
