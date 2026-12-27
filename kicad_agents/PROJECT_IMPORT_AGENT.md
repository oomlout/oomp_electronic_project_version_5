# Project import agent

For a sustained queue run use `py -3 -u -m boards.ingestion.intake.working` from the repository root after checking for a live supervisor. It invokes the helper once per repository and stops for review or a failed check. If TODO rows remain at exhaustion, follow [the existing-repository checks](../boards/ingestion/README.md#repositories-already-in-config) for additional boards sharing a GitHub repository.

For a multi-repository Terra run, follow [the ingestion runbook](../boards/ingestion/README.md). Keep a single queue writer. Use a unique `--run-root` per invocation and preserve the result and inspection together. One result can cover multiple designs even though `definition_file` points to just the first one. The source worker reads every entry in `boards_added` and uses the inspected revision.

Use this procedure exactly. The Python helper owns queue ordering, Git, board
discovery, version selection, names, URLs, YAML formatting, duplicate checks,
and status updates. It writes one `config/part_details/<id>/working.yaml` per
accepted board. Use `make.bat <id> --fetch` to acquire sources and build a selected
board after import. Do not edit `config` manually during the queue operation.

For a batch, check the [guides without contacts](../boards/ingestion/README.md#resolve-a-guide-with-no-contacts) and [outline evidence](../boards/ingestion/README.md#boards-without-a-conventional-outline) before reporting completion. Compare `references.ready` with the acquired board count. Check new PDF leaders with `.\.venv\Scripts\python.exe -m boards.ingestion.audit.leaders.working --since <UTC-start>` using the timestamp of the first build. Keep blank and legacy schematic cases visible in the handoff.

## One-repository loop

1. From the repository root run:

   ```powershell
   python -m kicad_agents.project_import_agent run
   ```

2. If it exits successfully, read the printed `result.yaml`, report the
   repository and board count, then stop. One run imports one repository.

   Python first reads the actual Eagle `.brd` and matching `.sch` blobs. If
   either uses the old binary format, no project definition is added. The queue
   row is marked `INGESTED` with a `too old` note and the run stops successfully.

3. For native KiCad boards, check the [legacy source guidance](../boards/ingestion/README.md#native-kicad-and-legacy-schematics). When the helper exits with code 2, open the printed `inspection.yaml` and adjacent
   - After acquisition, run `.\.venv\Scripts\python.exe -m boards.ingestion.legacy.working <id>` for a preserved legacy sheet. Review the root and supplemental results separately. Keep symbol identity checks separate from netlist verification.
   `decision.yaml`. Review only entries listed under `ambiguous`.

4. In `decision.yaml`:

   - Keep a path in `include_paths` only when it is a real source board.
   - For [case-sensitive Git paths](../boards/ingestion/README.md#filenames-differing-only-by-case), compare pinned file hashes and schematic associations before selecting a layout. Review `identical_pcbs` when auditing earlier IDs.
   - Put panels, arrays, fabrication copies, backups, and superseded revisions
     in `exclude_paths`.
   - Review [test fixtures](../boards/ingestion/README.md#test-fixtures-and-mechanical-plates) individually. Keep independently wired boards with their own schematics. Record evidence for excluding mechanical plates and leave receiver SKUs off the test board.
   - Use `overrides` for `board` or `board_name` corrections. For a missing same-name Eagle schematic, follow [the schematic pairing procedure](../boards/ingestion/README.md#different-eagle-filenames) before specifying `schematic_path`.
   - Only a reviewed isolated via array with no component pads and no Eagle schematic anywhere in the inspected tree qualifies for `board_only: true`. Follow the same procedure above, retain the original board and confirm the KiCad via count. Record the missing schematic.
   - Record PCB-only artwork and undrawn shell pins individually. Check the device gates, pad mappings and actual nets before accepting a pair. Keep conflicting or ambiguous circuits in review.
   - For a shared vendor README, distinguish each board by its markings and schematic. Resolve the vendor SKU after publishing with the [product review helper](../boards/ingestion/products/review/working.py). Preview the change before applying it.
   - Check the actual silkscreen layers, package and dimensions against the vendor listing. For the single missing-family finding only, see the [manual candidate procedure](../boards/ingestion/README.md#product-evidence). Preserve conflicting identities for review.
   - Inspect high header counts on prototyping boards. Confirm commoned pads and optional strap notes in the original files. Follow [the board feature review](../config/part_details/README.md#review-prototyping-holes) and preserve real terminal positions.
   - Check the drill drawing against the source signal pins. Eagle `P$` pad names can denote [ordinary component leads](../boards/ingestion/README.md#electrical-contacts-and-mechanical-drills). Verify the schematic pin map before classifying a footprint as mechanical.
   - Check [overhanging modules](../boards/ingestion/README.md#footprints-extending-past-the-board) when `cad.off_board_holes` is populated. Confirm the dimensioned sheet shows PCB drills and retain the module coordinates in the CAD evidence.
   - Review [empty pinouts](../boards/ingestion/README.md#empty-pinouts) after publishing. Inspect shield connectors, sewing pads and programming contacts even when they use U references or are excluded from the physical BOM.
   - For [mechanical boards](../boards/ingestion/README.md#mechanical-boards), verify the absence of electrical connections. Check standalone and footprint holes against the original outline and dimensioned pages. Record any difference between printed labels and actual drills.
   - Check [populated pinouts](../boards/ingestion/README.md#checking-a-populated-connector-table) too. Compare the mating contact count with the vendor layout. Inspect retaining tabs, duplicate outlines and X references that may be chips or crystals.
   - Check the [drawing examples](../report/pinout_trace_examples.pdf) when reading a dense layout. Track each callout by its connector and PCB pad number. Expect straight runs with short 45-degree bends. The table keeps CSV order even when labels move to avoid a crossing. For artwork-only changes use the saved-CAD refresh worker when requested.
   - Check [shield headers, card sockets and antenna connectors](../boards/ingestion/README.md#shield-and-socket-contacts) under U, B and E references. Follow switch and shield nets on each board before naming contacts.
   - When contacts overlap in front view, check [both copper faces](../boards/ingestion/README.md#opposite-faces-at-the-same-coordinates). Keep distinct physical pads on each face. Trace any wired NC or RSV pad through nearby level shifters before marking it unused.
   - Use `py -3 -m boards.ingestion.status.working --verify-pinouts` after publishing. Review missing overrides against KiCad's converted references. NEO_OUT on the source can be NEO_OUT0 on the converted board.
   - For a [FeatherWing](../boards/ingestion/README.md#featherwing-host-headers), check every MS reference, including MICROSHIELD variants. The read-only `--draft` option traces 28 logical positions per header. Some surface headers have two distinct lands per position. Confirm both nets, the physical contact count and any connections at reserved positions before using a draft. Trace each solder link before describing its function.
   - Check [auxiliary contacts](../boards/ingestion/README.md#checking-auxiliary-contacts) with `py -3 -m boards.ingestion.eagle.contacts.working <id> JP1 JP2` using the actual references. Include single input and output pads. Compare both ends of each route with the schematic. Use `--chain` for point-to-point pixel order. Review conflicting nets and unmapped lands before editing.
   - Look for [Pi and Pico host headers](../boards/ingestion/README.md#raspberry-pi-and-pico-host-contacts) under RPI, U, U$ and CB. Check paired lands, SMD copper faces and separate expansion rows. Add `--check-guide` to the Eagle contact command after publishing to compare the CSV directly with the original pins, nets and relative positions. Verify every reference independently if a footprint was renamed or a support tab was excluded.
   - For guides showing every physical land, use `--all-pads` to verify unmapped positions too. Keep every unused numbered contact. Check the SMD side per pad on USB, display, board-to-board and edge connectors. Use a routed copper endpoint to resolve mirrored rotations.
   - Check [terminal and socket order](../boards/ingestion/README.md#checking-terminal-and-socket-order) by following nets across relays and level shifters. Identify relay states from COM, NC and NO on the selected symbol. Keep physical cable numbers separate from connector footprint numbers.
   - For [ingestion only](../boards/ingestion/README.md#build-and-verify), verify the source, board references, PCB layers and applicable schematic sheets. Leave Blender and production exports out of the queue.
   - For requested full builds, before promoting saved references run `py -3 -m boards.ingestion.audit.promotion.working <id>`. Review any local file differences. Use the [publisher restart instructions](../boards/ingestion/README.md) and check free disk space between boards. Keep the saved workbook for recovery. Verify the exports, studio image, checks and PDFs after publication.
   - After conversion, compare every authored connector reference with the generated CSV. KiCad can append a zero, as on MIDIIN0, MIDIOUT0 and NEO_OUT0. Check pad numbers and nets before updating a name. Check for alternate connectors at the same position and describe which footprints can be populated together.
   - Reconcile [clip contacts and probe pads](../boards/ingestion/README.md#plated-clip-contacts-and-probe-pads) against the schematic and BOM. Verify that every exposed user contact stays visible after a purchasing exclusion. Check each revision separately, especially the reversed Hallowing M0 and M4 contact order.
   - For [wearable boards](../boards/ingestion/README.md#plated-contacts-on-wearable-boards), check the plated contacts in both the pin table and BOM. Retain each physical location, including contacts that share a net.
   - Compare the device mapping and pad nets before excluding mounting tabs. Keep unused numbered contacts, wired variants and authored descriptions. See the Sparkle Motion Stick, Sunny Buddy and Qwiic RFID examples in the ingestion guide.
   - For repeated components, preserve every reference and its match evidence. The matcher reuses identical candidate rankings within one board. Verify each reference independently for overrides, placement and eligibility before approving a match.
   - Verify [product identity](../boards/ingestion/README.md#product-evidence) using the exact revision and part markings. Check the destination after redirects. Flag historical links that fail or lead to a different board and preserve the pinned CAD evidence.
   - Distinguish [solder bridges, test contacts and physical headers](../boards/ingestion/README.md#solder-jumpers-and-test-contacts) from pad geometry. Preserve useful test contacts on the pinout even when they need no purchased component.
   - Never invent a path and never change repository metadata.

5. Commit the reviewed packet:

   ```powershell
   python -m kicad_agents.project_import_agent commit --inspection <inspection.yaml> --decisions <decision.yaml>
   ```

6. Run these checks and stop on any failure:

   ```powershell
   python -m pytest kicad_agents/tests/test_project_import_agent.py -q
   python -m pytest kicad_agents/tests/test_agents.py -q -k project_data_declares_one_current_version_per_board
   ```

Never import more than one repository per invocation. Never create historical
version records: every selected board receives exactly one `version: current`
record, and Python chooses the newest revision within a detected board family.
