# Local catalogue build

Run from the repository root with the project virtual environment. The build stays on disk. It does not commit, push or deploy a Pages site.

| Command | Inputs |
|---|---|
| `make.bat all` | Check conversion and matching for each definition and run the entire documentation build. |
| `make.bat all --assets-only` | Reuse saved conversions and matches. Refresh the drawings, board references, functional catalogue and atlas. |
| `make.bat all --catalogue-only` | Resume the shared pass after the individual project builds have succeeded. |
| `make.bat all --full` | Also run the production, KiCad export and Blender stages. |

## What is generated

1. The [board builder](../working.py) checks the CAD definition and reference manifest, draws the board reference, dimensions, pinout, preview images and printable sheets, and refreshes generated sections of the two board READMEs. Saved-input runs use three isolated PDF workers.
2. The [catalogue pass](stages.py) checks the live inventory against the reconciled board IDs, refreshes the local MCP index and reserves any new numbered function examples.
3. The [diagram pass](diagrams.py) reads the reconciled analysis for each board, checks its hash and projects the technical hierarchy into the functional PDF and PNG. The ten original projects also have detail sheets and comparison graphics. The diagram hash manifest allows unchanged outputs to be reused and catches local edits.
4. The shared square index supplies the function and pattern publishers. They draw circuit examples and pattern summaries, refresh the hierarchy and keep source-specific placements in the example folders.
5. The [atlas](../../board_atlas/README.md) rebuilds the five multi-page guides, four category families, role illustrations, contact sheets, survey, offline search and Markdown. The project square and links are written after the example addresses exist. The root overview is updated only within its markers.
6. The final checks read diagrams, links and board reference files, including the original source hashes and printable page counts. See [coverage](../../../report/board_assets.md) and [the documentation survey](../../../report/board_atlas/README.md).

The [navigation check](../navigation/working.py) compares the current project and part trees, the active connector and atlas pages, and their local destinations. Superseded proposals remain in the historical records. Only unreferenced generated pages move to `data_not_in_git/navigation_archive` with their SHA-256 manifest. Standalone full navigation builds use the same cleanup. A filtered navigation build never prunes other pages.

## Recovery

Keep the original files, numbered registries and review evidence. A changed or missing reconciliation record requires a harvest review. The build cannot decide circuit membership. If a project fails, repair its reported cause and repeat the same command. A missing outline is reported separately and still allows the shared pass to finish. Its dimensional sheets require a supported outline.

Use `--catalogue-only` to repeat a failed shared stage after fixing the cause. It still checks the individual reference packages. A single-project build does not refresh the collection-wide counts. The existing interactive board and schematic exports, historical harvest packets and hardware review decisions remain inputs to this publication pass.
