# Historical BAR staging inputs

Archive prepared 2026-12-01 UTC. The manifest records two macOS packaging working directories whose listed entries are identical to the formal v1.0.3 app. File times in the manifest are the original filesystem modification times in nanoseconds since the Unix epoch.

To materialize an old staging directory, supply the retained formal BAR.app or extract it from the matching release ZIP identified in the manifest. The original ZIP is a draft asset and may require repository access. The public restore branch contains the inventory and tool. The app supplies the redistributable payload, including any build-time provenance present in the original version.

Run `python3 restore.py --app "/path/to/BAR.app" --project "/path/to/port"` with Python 3.11 or later. To inspect the restoration independently, use an existing empty directory as the project destination. Existing conflicting files stop the operation. The recovery contract covers file bytes and access modes, original file modification times on newly restored regular files, and relative link targets. Unique October staging inputs remain in the local archive.
