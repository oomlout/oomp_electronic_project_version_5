# Board atlas for Terra

[Offline catalogue](../../report/board_atlas/index.html) · [Browse by group](../../report/board_atlas/catalogue.md) · [Coverage](../../report/board_atlas/README.md) · [Pilot pages](../../report/board_atlas/contact.png) · [Pilot findings](../../report/board_atlas/pilot.md)

## Part families and evidence

The four part families live directly under [navigation](../../navigation/README.md). Keep the [filter tables](../../report/board_atlas/catalogue.md) and search under reports so they do not duplicate the taxonomy. The [offline catalogue](../../report/board_atlas/index.html) can combine their filters. A board may appear under several branches. Counts at each level use distinct project IDs.

| Family | Evidence rule | Limits |
|---|---|---|
| [Interface](../../parts/interface/README.md) | Look for the signal set on one device or connector. Keep the actual pin and net names. | An internal bus may never reach a socket. Names cannot establish operating mode. |
| [Connector standard](../../parts/connector_standard/README.md) | A named I²C socket must also show SDA, SCL, a supply and a return. Debug and expansion connectors have separate signal, geometry and name checks. | Pitch alone is insufficient. Check orientation and numbering. |
| [Form factor](../../parts/form_factor/README.md) | Use explicit project names, board patterns or identified header arrangements. | Names suggest fit. Compare mounting holes and clearances before assembly. Orientation is a separate filter. |
| [Component role](../../parts/component_role/README.md) | Examine the local block, rail, reference and connected nets. Capacitors inherit the circuit analysis and its recorded or inferred association. | An open jumper may disable a pull-up. Confirm component function against the source. |

Edit [category definitions](../../config/board_atlas/categories.yaml) and [role definitions](../../report/functional_blocks/proposals/component_roles/starter_roles.yaml) with the [discovery rules](categories/collect.py). Slash-separated path segments define taxonomy levels. A category gets one local part ID. A project gets one permanent example within each matching leaf, with all references together. Never renumber or recycle entries in [the registry](../../config/board_atlas/example_numbers.json). Keep human notes outside the generated Markdown markers.

The [index](../../report/board_atlas/categories.json) records the source analysis hash, canonical pattern, functional block IDs and example paths for each project. Reconcile the harvest and rebuild the functional squares before refreshing categories after CAD changes. The category generator reads reconciled analyses, checks board identities and hashes, and leaves the electronics library untouched.

Keep [component role sketches](../../report/board_atlas/component_roles.png) independent of any board. Each [drawing](categories/roles.py) highlights the part doing the job and describes its purpose in a sentence. Keep the actual reference, net names and fitted-state caveats in the example table. A generic pull-up or switch sketch may use different polarity from a specific implementation.

## Run from the checkout root

Use the project virtual environment with PyYAML, Pillow and PyMuPDF. Supply the existing build/mcp/catalog.json and saved board data. These commands never invoke an asset build or refresh MCP.

~~~powershell
$py = '.\.venv\Scripts\python.exe'
& $py -B -m boards.board_atlas.working survey
& $py -B -m boards.board_atlas.working pilot
& $py -B -m boards.board_atlas.working verify
& $py -B -m pytest -q -p no:cacheprovider tests/test_board_atlas.py tests/test_board_atlas_catalogue.py
~~~

- **survey** rebuilds categories, checks the original bytes and board definitions, updates survey records and refreshes the board Markdown sections. Use **categories** to rebuild the four families and update board links using the saved survey when only classification rules change.
- **pilot** uses the five IDs in [pilot.yaml](../../config/board_atlas/pilot.yaml), then refreshes their status and the aggregate outputs. Unchanged guide recipes with matching PDF and thumbnail hashes skip drawing. No collection-wide drawing command exists. Run after survey on a new checkout.
- **refresh ID [ID ...]** rescans selected boards, for example when block analyses arrive. **publish** rebuilds navigation and reports from the existing boards.json and saved MCP terms. Run survey for a changed board roster or changed classification rules.
- **verify** checks published status, link targets, CSV and search coverage and pilot input/output hashes. Node is optional for the offline script smoke test. Inspect the contact sheet and actual PDFs for visual quality.
- No timestamps are embedded. Keep the full checkout layout so relative links reach parts and reports.

## Reading the evidence

Paths in status evidence are repository-relative. Asset paths in boards.json start at each board's oomp_normalized folder. The repository owner is the manufacturer proxy. Revision is the saved project version, which may simply be current. Component groups prefer a matched OOMP ID, falling back to a value or footprint. Search also includes saved MCP value terms. No candidate ID is promoted.

- **Identification** checks source SHA-256 against original/source_manifest.yaml and the presence of identity fields and component-count agreement. It cannot confirm a fitted component or the accuracy of an upstream title.
- **Mechanical** requires a saved CAD outline and a dimension PDF matching the reference manifest hash. The survey records nonempty saved layer entries with a corresponding local plot. It does not validate physical tolerances.
- **Electrical** uses BOM rows, pin rows, netlist symbols and terminals, sheets, routing and layer provenance. Inferred interface hints require paired exact PCB labels. A connector row can describe a shield tab. Missing contacts need inspection even on a board that might have none.
- **Explanation** tracks analysis/functional_blocks.yaml and presentation/functional_blocks.png. Missing either leaves work pending. A pair supports an inferred explanation. Grouping resolves each occurrence through the functional square example registry to its canonical family.
- **Illustrations** distinguishes a saved thumbnail from a pilot guide. **Review** stays missing without scoped human sign-off. No automated check or component match supplies that sign-off.
- **Not applicable** is scoped to views lacking required evidence, such as a sheet annotation without a usable saved sheet. It never waives a documentation gap. No axis certifies circuit operation.

The guides use the shared OOMP A4 frame, CAD outline and saved pad geometry. Net colours use literal reference, pad number and net agreement across schematic and PCB. Track overlays show only straight saved segments, superimposed in front projection. Simplified pad shapes and dotted distance rulers are illustrative. Supply names do not specify permissible voltage or direction. Capacitor roles need data-sheet and placement review. The annotations highlight reference text on a crop of the first saved sheet. Read the full source PDF for context.
