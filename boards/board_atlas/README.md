# Board atlas for Terra

[Offline catalogue](../../navigation/atlas/index.html) · [Browse by group](../../navigation/atlas/README.md) · [Coverage](../../report/board_atlas/README.md) · [Pilot pages](../../report/board_atlas/contact.png) · [Pilot findings](../../report/board_atlas/pilot.md)

## Integration note

When the shared navigation is ready, link to [navigation/atlas/README.md](../../navigation/atlas/README.md) for repository browsing and [navigation/atlas/index.html](../../navigation/atlas/index.html) for local search. Keep the checkout layout so relative links reach parts and reports. No server, CDN or index update is needed. The HTML search, comparison table and pilot filter run in the browser. Markdown board pages may open as source in local browsers.

## Run from the checkout root

Use the project virtual environment with PyYAML, Pillow and PyMuPDF. Supply the existing build/mcp/catalog.json and saved board data. These commands never invoke an asset build or refresh MCP.

~~~powershell
$py = '.\.venv\Scripts\python.exe'
& $py -B -m boards.board_atlas.working survey
& $py -B -m boards.board_atlas.working pilot
& $py -B -m boards.board_atlas.working verify
& $py -B -m pytest -q -p no:cacheprovider tests/test_board_atlas.py tests/test_board_atlas_catalogue.py
~~~

- **survey** reconciles the saved catalogue against the definition folders, checks original bytes, reads the local evidence and publishes the full status and navigation snapshot. Two workers maximum. It reads the inputs again to detect changed files and writes only byte changes.
- **pilot** uses the five IDs in [pilot.yaml](../../config/board_atlas/pilot.yaml), then refreshes their status and the aggregate outputs. Unchanged guide recipes with matching PDF and thumbnail hashes skip drawing. No collection-wide drawing command exists. Run after survey on a new checkout.
- **refresh ID [ID ...]** rescans selected boards, for example when block analyses arrive. **publish** rebuilds navigation and reports from the existing boards.json and saved MCP terms. Run survey for a changed board roster or changed classification rules.
- **verify** checks published status, link targets, CSV and search coverage and pilot input/output hashes. Node is optional for the offline script smoke test. Inspect the contact sheet and actual PDFs for visual quality.
- Only atlas files are replaced. No timestamps are embedded. Do not hand-edit generated pages. The definition, manifest, existing presentation, MCP files and optional block pair remain upstream inputs.

## Reading the evidence

Paths in status evidence are repository-relative. Asset paths in boards.json start at each board's oomp_normalized folder. The repository owner is the manufacturer proxy. Revision is the saved project version, which may simply be current. Component groups prefer a matched OOMP ID, falling back to a value or footprint. Search also includes saved MCP value terms. No candidate ID is promoted.

- **Identification** checks source SHA-256 against original/source_manifest.yaml and the presence of identity fields and component-count agreement. It cannot confirm a fitted component or the accuracy of an upstream title.
- **Mechanical** requires a saved CAD outline and a dimension PDF matching the reference manifest hash. The survey records nonempty saved layer entries with a corresponding local plot. It does not validate physical tolerances.
- **Electrical** uses BOM rows, pin rows, netlist symbols and terminals, sheets, routing and layer provenance. Inferred interface hints require paired exact PCB labels. A connector row can describe a shield tab. Missing contacts need inspection even on a board that might have none.
- **Explanation** tracks analysis/functional_blocks.yaml and presentation/functional_blocks.png. Missing either leaves work pending. A pair supports an inferred explanation. Grouping uses blocks[].part_id.
- **Illustrations** distinguishes a saved thumbnail from a pilot guide. **Review** stays missing without scoped human sign-off. No automated check or component match supplies that sign-off.
- **Not applicable** is scoped to views lacking required evidence, such as a sheet annotation without a usable saved sheet. It never waives a documentation gap. No axis certifies circuit operation.

The guides use the shared OOMP A4 frame, CAD outline and saved pad geometry. Net colours use literal reference, pad number and net agreement across schematic and PCB. Track overlays show only straight saved segments, superimposed in front projection. Simplified pad shapes and dotted distance rulers are illustrative. Supply names do not specify permissible voltage or direction. Capacitor roles need data-sheet and placement review. The annotations highlight reference text on a crop of the first saved sheet. Read the full source PDF for context.
