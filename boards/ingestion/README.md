# Terra project ingestion

For new board intake follow [the source checklist](source_check/README.md). Collect the original files and authored definition, verify them, install new IDs and record the handoff. Stop there. Defer technical investigation. The old TODO queue and full build procedures below apply only when requested separately. Never restart the expansion supervisor to collect sources.

Work from the repository root. Read [AGENTS.md](../../AGENTS.md), [README_AI.md](../../README_AI.md), [the importer guide](../../kicad_agents/PROJECT_IMPORT_AGENT.md) and [board definitions](../../config/part_details/README.md).

## Legacy queue and production recovery

After a change to the matcher run `.\.venv\Scripts\python.exe -m boards.ingestion.audit.features.working` from the project root using the local Python environment. Append space-separated board IDs to limit the check. This reads the analysis identified by the saved match hash and compares current feature rules with the BOM and plated contact rows. Investigate each discrepancy on the original PCB. A clean report only covers known rules. Still inspect unusual unmatched footprints and the actual sheet previews.

Run `py -3 -m boards.ingestion.status.working --verify-pinouts --json` after publication. It compares each completed board's CSV with generated CAD rows, including duplicate positions, then checks explicit inclusions, exclusions, names and descriptions independently. Resolve the reported reference against the actual converted footprint and source net. For example, on both NeoPXL8 Wings the Eagle reference NEO_OUT becomes NEO_OUT0. Use the converted reference in the authored override and retain the original in review notes. Check the preview and unchanged nets after regenerating. Agreement between files cannot establish that every physical connector was identified.

For an independent source check use `py -3 -m boards.ingestion.status.working --verify-sources --json`. Compare the number of verified definitions with the completed source receipts. Each receipt must match an inspected Git revision and every preserved source file must pass its local manifest hash. An upstream license file count describes the files available to read. It cannot establish permission to reuse a design. New arrivals during a live scan can briefly be missing a packet or receipt. Recheck any discrepancy against the live workers.

Run `py -3 -m boards.ingestion.status.working` first. Add `--json` for a machine-readable snapshot. This reads the queue and local receipts without running CAD or loading the component catalogue. Repository counts cover the whole queue. The source, reference, PCB and schematic counts cover this local run. The last logged stage can be stale after an interruption. Check the process and the individual board log before restarting.

1. Inspect `data_not_in_git/ingestion_swarm/ledger.md`, `imports.jsonl`, `source_intake.jsonl` and recent process output. Check live process IDs and command lines. A slow command, old log, timeout observing a session or an existing lock file does not establish that a process exited.
2. Keep one importer and one owner per board. Record worker, project ID, stage, start, outcome and log path. Give parallel workers independent project IDs. A helper's `ADDED` status only confirms a definition. Report separate numbers for imported repositories, definitions, verified sources, ready reference packages and complete asset sets.
3. Stay within available memory. During memory pressure, prioritize queue review, pinned source acquisition and verification. Use one heavy KiCad or Blender build at a time until resource measurements justify more. Review a slow DRC process against its configured timeout and CPU before acting.
4. Use the repository Python environment. On Windows `python` can be the Microsoft Store alias. Use `.\.venv\Scripts\python.exe` for project work and `.\mcp_server\.venv\Scripts\python.exe` for MCP tools. Keep temporary files and logs in ignored storage. Do not run auto-publishing launchers or clear matches.
5. Before editing a loaded generator, request a stop between boards and confirm the relevant worker exited. A running Python process can still use old functions while recording a signature from the updated files. If an edit overlapped a build, check all boards built in that interval against a fresh extraction. Use `--assets-only --force` for affected connector sheets, verify the unchanged BOM, PCB and match hashes, then resume the publisher.

## Import and acquire sources

Keep using the live supervisor if there is one. Otherwise apply the [one-repository procedure](../../kicad_agents/PROJECT_IMPORT_AGENT.md) with a distinct packet directory for each invocation.

For a collection run use `py -3 -u -m boards.ingestion.intake.working`. It runs one helper per repository and the two prescribed checks after every successful invocation. Add `--once` for one repository. Use `stop_imports` in the state directory to request an exit between repositories. The supervisor exits on review, failure or queue exhaustion. Inspect the last event in `imports.jsonl` and confirm the recorded supervisor PID and children have exited before retrying. An interrupted packet needs a check of the definition folder, result and queue status before restarting. Retain any incomplete packet for diagnosis.

For a single manual inspection and import, use the following command only when the supervisor is absent.

```powershell
$state = 'data_not_in_git/ingestion_swarm'
$packet = Join-Path "$state/serialized_imports" ([guid]::NewGuid().ToString('N'))
.\.venv\Scripts\python.exe -m kicad_agents.project_import_agent run --run-root $packet
```

Handle exit 2 with the inspection and decision packet. Never approve all ambiguous candidates automatically. Keep panels, fabrication copies, superseded revisions and old binary exclusions separate. Read the actual outcome for successful runs and run the importer's prescribed tests. The helper's `commit` applies a reviewed packet locally. Do not commit or push to Git.

For LilyPad boards, check every `PETAL` package against both Eagle files. Count the plated pad and check the actual drill. SEWTAP6 uses 2.2 mm on these boards. SEWTAP8, SEWTAP9 and SEWTAP10 use 2.794 mm. Review the package suffix assigned by KiCad before grouping individual references under `project_board_features`. Include the wiring contact in `connector_overrides`. Some artwork named PETAL lacks electrical pads. The 11 metal snaps on Arduino SimpleSnap are assembly hardware. Verify the ten paste-free test and programming lands separately.

On the [AAA supply](../../config/part_details/oomp_project_github_sparkfun_lily_pad_power_supply_lilypad_power_supply_current/working.yaml), follow U$1 through F1 to the boosted rail. U$2, U$4 and U$5 are ground. TP1 is the battery input before S1. The LiPower board uses U$2 on the diode anode instead. On the E-Sewing Kit, BUTTON- goes to VCC. Read the net before interpreting the sign. For ProtoSnap panels, state whether labels describe the intact or separated board.

On [LilyTwinkle](../../config/part_details/oomp_project_github_sparkfun_lily_twinkle_proto_snap_spark_fun_proto_snap_lily_twinkle_current/working.yaml), Eagle's `3_LED+` becomes `UNK3_LED+0` in the saved PCB. KiCad can also split one package into `PETAL-SMALL` and `PETAL-SMALL_1`. Read the converted board before building a `project_board_features` group. When matching fails, look for the staged PCB under the run's workbook. Check each pad, signal and position. Use exact converted names, including the numeric suffix. Keep an unknown-reference error visible until the revised annotations pass.

For SparkFun gator boards compare the original package with the clip contact in the schematic. The full-size GATOR has two plated 4.0005 mm holes on the same signal. GATOR_MINI and TAB_GATOR_MINI have one each. Keep every hole in the guide and exclude the integrated contacts from purchases. Check artwork separately. For an unnamed supply net trace the transistor drain and source individually. On gator:starter the RGB channels reach D1 via R8 for red, R9 for blue and R10 for green.

### Resolve a guide with no contacts

Check the original elements and signals against the converted footprints, then select the evidence the reader needs.

- On the ICD/ICD2 adapter, `HEADERS` becomes `HEADERS0`. Each of the six numbered positions goes to the same number at RJ11. Check the rear numbering and both rows of the guide. The original anonymous net numbers run 2 through 6, then 1. Do not use these as pin numbers.
- On Alphabet Boards each tile is the board itself. All 100 footprints contain their own perimeter, four plated pads and three top copper strokes. Locate the front legend inside each tile. There are 98 letters and two blanks, U$4 and U$5. Keep the 400 positions and leave unnamed nets empty. These tiles have no component purchases.
- The Wombat has 1,124 individual plated holes and four mechanical drills. Confirm one via per signal and no tracks. Check the relative position and drill of every via against the conversion. Set `project_eagle_via_array` with the original SHA-256 and via count once verified. For Wombat also set `empty_schematic: true`. The sheet contains no parts or nets. Big Red Box has no original sheet. Keep those cases separate.

For a manual repair, compare the existing board log, source receipt and published part counts before and after the change. A changed analysis hash can reflect a rebuild. Compare the actual matching decisions as well. Review the first and last page, and every page affected by a renamed connector.

### Boards without a conventional outline

Compare `references` with `last build stages`. A completed layer and schematic pass can still leave `missing_outline`. Check the original Dimension layer before estimating a size. The status command now lists incomplete reference packages under build errors.

For the [Through-Hole Christmas Kit](../../config/part_details/oomp_project_github_sparkfun_through_hole_christmas_kit_christmas_kit_current/working.yaml), the original tree consists of 29,105 square tiles at 0.1016 mm pitch. The importer makes one Edge.Cuts zone per square. After inspecting the original bitmap, set `project_eagle_dimension_raster` with `tiles` and `pitch_mm` for this case. The [outline reader](../cad/outline/raster/working.py) compares the complete source and converted grids, then follows the outside edge. Reject mixed geometry, missing tiles, disconnected shapes and ambiguous boundaries. Verify the tree, star, drill and all eight connections in the sheets. The outline describes the outer extent of the artwork only. Never use it to generate milling or manufacturing files.

### Native KiCad and legacy schematics

On the Lumenati 90L, 90R, 3×3 and 8-Stick follow both signal paths from J1 through the entire LED chain to J2. Each APA102 data output on pad 6 connects to pad 1 on the next LED. Clock goes from pad 5 to pad 2. The 3×3 has direct outputs, while the other three route clock through JP1 and data through JP2. Keep the solder jumpers out of the BOM. Ground is J1 pin 1 and J2 pin 4.

Read each sheet's `symbols` inventory. It lists exact names, local definitions, aliases, missing names and names with multiple definitions. For the [RFD77402 board](../../config/part_details/oomp_project_github_sparkfun_qwiic_distance_rfd77402_rfd77402_to_f_sensor_current/working.yaml) the cache defines +3V3 with the alias +3.3V. Two logo definitions have a leading tilde. Confirm these in the original library. Do not strip the tilde from a PCB signal such as ~INT. Verify symbol pins, orientation and nets separately even when every name is found.

Check similar products independently. The [Lumenati 4-pack](../../config/part_details/oomp_project_github_sparkfun_lumenati_4_pack_lumenati_4_pack_current/working.yaml) uses J1 for 5 V and J2 for clock input, whereas the 8-pack uses J1 for clock input. Cross-check each pad against the first and last LED pins. On [RedBoard Edge](../../config/part_details/oomp_project_github_sparkfun_red_board_edge_red_board_edge_current/working.yaml) the value of J2 contains SMT but the PCB has six plated holes at 2.54 mm centres. Record the conflict and check pad geometry before choosing a header.

Check `repeated_pcb_references` and inspect every placement by position, pad number and net. On the [TinyFPGA-A programmer](../../config/part_details/oomp_project_github_adafruit_adafruit_circuit_python_jtag_tiny_fpga_a_programmer_current/working.yaml), one J2 symbol has four locations on the PCB. They share the same signals. Preserve those coordinates and flag the assembly choice. The legacy cache maps the JTAG lines to PIC pins 4 through 7. Test pads TP1 to TP3 use different references on the board. Verify their schematic paths before assigning signals. A matching cache entry alone does not prove connectivity.

For [Lumenati 8-pack](../../config/part_details/oomp_project_github_sparkfun_lumenati_8_pack_lumenati_8_pack_current/working.yaml), the original PCB has blank logo and fiducial references, repeated REF** line graphics and a Ref** mounting hole. Keep all unlinked positions in the report. Compare the schematic timestamps with the PCB paths even where footprint revisions differ. J1 to J8 are individual copper pads. Use the schematic values, rear legend and first and last LED nets to name the signals. Record each as a board feature and explicitly include it in the connector table. Keep generic PCB capacitor values separate from the capacitance given by the legacy sheet.

Run `.\.venv\Scripts\python.exe -m boards.ingestion.legacy.working <id>` on acquired projects with a legacy schematic warning. This read-only comparison verifies the source receipt and hashes, then compares each original sheet against the board independently. Check repeated references, unmatched fields, child sheet links and PCB-only footprints. Paths below the root and multi-unit devices need individual review.

For a single flat legacy sheet with a preserved same-name project and symbol cache, the [scratch export helper](legacy/export/README.md) can produce a hash-recorded XML netlist and PDF. It does not create a modern schematic, publish MCP assets, extract placements or verify PCB connectivity. Independently compare the source pin maps and exported nets with the board before using the result.

The [Feather RISC-V](../../config/part_details/oomp_project_github_adafruit_feather_risc_v_pcb_feather_five_current/working.yaml) root matches all 50 devices, including E310-G000 and SAMD21E. Its original README points to adafruit/kicad-libs. The referenced cache is absent. Keep the warning until the pin mapping and connectivity have been verified.

On the [Shield Card](../../config/part_details/oomp_project_github_sparkfun_stupid_arduinos_shield_card_current/working.yaml) the 28 edge contacts have empty references. The analysis uses `board_only_` followed by the first eight characters of the footprint UUID. Verify that each key is unique and check the footprint and copper dimensions before using it in `project_board_features`. Include those same keys in `connector_overrides` to keep the connections visible. Count 14 fingers per face, 32 B1 pads and three four-pad groups marked `>NAME`. The guide has 72 entries, with the complete keys in the CSV. B1 pads SCL and SDA go to D3 and D2. The source contains no schematic for the card.

On [SparkFun Pro Micro-ATX](../../config/part_details/oomp_project_github_sparkfun_stupid_arduinos_micro_atx_current/working.yaml), 17 differences are library prefixes. J13 and J16 have no matching board references or paths. Keep those two in the schematic evidence only. Check each `unlinked_placeholders` entry by position, pad type, drill and net. All 13 REF** footprints in this example are non-plated holes. The placeholder name alone cannot establish that.

When `project_source_format` is absent the project uses native KiCad. Use the inspected `project_source_paths` spelling for case-sensitive downloads. Keep normalized `working.*` filenames lowercase. Preserve a same-name `.kicad_dru` file when present.

For an unlinked legacy sheet compare each non-power symbol's F0 reference, F1 value, F2 footprint and U timestamp with the PCB reference, value, footprint and schematic path. On [Feather ICE40](../../config/part_details/oomp_project_github_adafruit_feather_ice40_pcb_feather_ice40_current/working.yaml), all 43 root records agree. Its U1 is ICE40UP5K-SG48. The separate fpga.sch contains five HX4K units with a CB132 footprint. None matches the board. Keep the original files intact. These comparisons identify the sheet but cannot verify the symbol pin mapping or the netlist.

An older KiCad `.sch` can have the same suffix as Eagle XML. Check the file header. A file starting with `EESchema Schematic File Version` belongs with its legacy KiCad project. For example, the Feather ICE40 board had a root sheet and a separate FPGA sheet. The root contained no child sheet references. Preserve the available project, sheets and cache libraries under `original/legacy_kicad` with original names. Treat supplemental sheets as separate evidence unless an explicit link proves they belong to the same hierarchy.

Look for `legacy_unconverted` in the build receipt. The original files are preserved, but a modern schematic still needs a successful conversion and a verified netlist. Do not describe the raw symbol record count as the number of fitted components. Work on copies when testing an upgrade. The installed KiCad CLI could not load the Feather's Eeschema version 2 source directly.

### Mechanical boards

When a connector guide is empty, check the source for pads, contacts and schematic nets. A ruler can legitimately have no electrical connections. For Eagle, take the leftmost X and uppermost Y from the source outline in millimetres. Run this read-only check with those two values for the board in question.

```powershell
py -3 -m boards.ingestion.eagle.drills.working oomp_project_github_sparkfun_spark_fun_pcb_ruler_spark_fun_ruler_current --origin 0 38.1
```

The SparkFun Ruler has 23 standalone holes and two in stand-off footprints. Expect 25 matches, no extras and none outside. Compare both dimensioned pages with the source, including the two 3.302 mm holes. Use actual drill diameters for geometry. Record any differing printed gauge labels in `project_review_notes`. Preserve the original frame-only schematic and leave the component list and pinout empty.

The check includes unplated holes outside the board. Review these separately when comparing against the drawing. Plated pads and vias require a separate electrical review.

### Empty pinouts

Read `empty_pinouts` in the status report. This lists completed packages whose last reference check counted zero pins. Verify the current CSV and the source board and sheet before deciding what belongs on the drawing. Compare every added reference, pad number and net against the original wiring. Include the description and preview every page of the regenerated pinout PDF.

- On the [Joystick Shield](../../config/part_details/oomp_project_github_sparkfun_joystick_shield_kit_spark_fun_joystick_shield_kit_current/working.yaml), U1 is the Arduino interface. Its 28 named pads include the joystick axes and switches. The two plain mounting holes stay off the pinout.
- For [16×8 mono](../../config/part_details/oomp_project_github_adafruit_adafruit_led_backpack_feather_wing_pcb_16x8_mono_led_feather_wing_current/working.yaml) and [7-segment](../../config/part_details/oomp_project_github_adafruit_adafruit_led_backpack_feather_wing_pcb_7_seg_featherwing_current/working.yaml) display FeatherWings, MS1 is the sole header. Read each Eagle device connection to identify all 28 positions. The board connects only 2, 4, 17 and 18 to VDD, GND, SDA and SCL. Mark the other positions unused and omit the two locating holes. Check for separate JP headers before applying this approach elsewhere.
- On the [Mini TFT with Joystick](../../config/part_details/oomp_project_github_adafruit_adafruit_mini_tft_with_joystick_featherwing_pcb_adafruit_mini_tft_wing_current/working.yaml), the same 28 positions serve different circuits. Follow both sides of each jumper. D5 and D6 lead through SJ1 and SJ2 to display CS and DC. SJ3 to SJ6 allow alternate routes. Keep the original N$ nets and show the GPIO names from the Eagle device. Do not merge the nets across a jumper. SCK and MOSI serve the TFT, while SDA and SCL go to the ATSAMD09.

When repairing an empty pinout from saved CAD, verify the three YAML copies, preserved source hashes, PDF pages and CSV rows. Check the BOM, converted PCB and match hashes are unchanged. Record a verified repair in `pinout_reviews.jsonl` with `id`, `commit`, UTC `time`, `pins`, `hashes` and `verified: true`. The status report ignores repairs from an earlier revision or an earlier build.
- On [LilyTiny](../../config/part_details/oomp_project_github_sparkfun_lily_tiny_lily_twinkle_lily_tiny_current/working.yaml), include six sewing contacts and the six J1 programmer contacts using `connector_overrides`. Check the imported footprint names individually. U$7 received a suffix. Keep these copper features out of the physical BOM using `project_board_features`. The linked vendor README explicitly documents identical hardware for two firmware variants. Require such evidence before associating multiple products with one layout.
- The bare SIK-DIP solderable breadboard has commoned strips and rails. Its reviewed empty connector table is intentional. Preserve the board geometry and avoid inventing fitted headers.

### Checking a populated connector table

Compare the table with the actual mating interface and check the first and last page. A nonempty table can still omit a connector or include internal parts.

The [trace layout contact sheet](../../report/pinout_trace_examples.pdf) opens five complete guides. Each sheet shows up to 18 contacts in CSV order. The callout from each pad follows horizontal and vertical runs with short 45-degree bends. Follow the signal name and the reference beneath it. Label order on the drawing can change to avoid crossed lines. Teal on the small outline marks the enlarged area. Both PCB faces are projected in the original front orientation. Keep a stopped refresh off while examples are under review.

To refresh a previously published diagram without converting or matching again, run `.\.venv\Scripts\python.exe -m boards.ingestion.pinout_refresh.working --only <id>`. For a requested collection refresh use `--all` instead. Run one refresh worker, separate from the publisher. It skips unfinished source receipts. Check `data_not_in_git/ingestion_swarm/pinout_refresh.jsonl` for errors. Stop between boards with `stop_pinout_refresh` in the same directory. Preserve any manually edited assets and compare the original and generated pin and BOM tables before resolving a conflict.

- An X prefix may denote a connector, a crystal or an integrated circuit. On the AS5600 and STSPIN220 boards X1 is the chip. Inspect the footprint and package before accepting the row.
- Check for shield headers, FPC connectors and micro:bit edge contacts under U, U$ and MB references. Some FeatherWing layouts describe the same header positions with an MS outline and separate 12 and 16 pin JP footprints. Avoid adding duplicate pin rows.
- On JST_SH4, MT1 and MT2 are mechanical retaining tabs. They can connect to ground. On other connectors, NC labels can describe real contacts. Exclude tabs only for a verified package with the expected numbered pads, two known support pads and the correct pad types. Keep unused numbered contacts. A manually described tab can still appear.
- On the Sparkle Motion Stick the USB_A-UGO4DD plug has four mating contacts. Its separate Eagle mounting gate maps MT to MNT1 and MNT2. Check for that exact six-pad footprint and two unwired lugs. On JST-2-SMD and 1X04_1MM_RA, check the two or four numbered contacts and both NC side tabs. Keep wired variants such as Sunny Buddy and preserve manual notes such as the Qwiic RFID fixing tabs. A schematic may lack unused numbered contacts, so retain their actual PCB positions.
- After a pinout-only change, check that pin identities, nets and coordinates of retained rows are unchanged. Compare the converted board, matching data and physical BOM hashes. Keep the original CAD geometry. Active-low labels such as Eagle `!ON-5V` can appear in KiCad as `~{ON-5V}`. Verify connectivity before accepting this spelling difference.
- Check the schematic library's pin-to-pad mapping for Micro-USB. On 4UCONN 20329 and SHOU MICROXNJ073 the five mating contacts can be accompanied by two base lands, four plated supports and plain locating holes. Omit the six supports only when their pad names, technologies and shared ground connection agree. Keep the ID contact even if unconnected. Preserve independent shield nets for review.
- For X references, check the placed device's package and land count. The WROOM32 module on the AirLift board has 39 lands. These describe the mounted radio. Use the headers for the board pinout. Do not infer the IC model solely from a footprint name. For example, SGP30 is also used as a footprint for SGP40.

### Shield and socket contacts

Compare each header variant with its own PCB. CH549 and CH552 Type C Power Delivery share CC1 and CC2 on J1.3 and J1.4. J2.5 through J2.7 differ. The CH549 uses P3.4, P2.2 and P2.4. The CH552 uses P3.2, P3.3 and P3.4. On both designs J4 and J5 carry VUSB, while J2.2 uses the regulator output.

On the BeagleBone Black Proto Cape, U$1 carries P8 and P9. The four breakout rows U$2 through U$5 number their pads from 2 to 24. Compare both the net and the X position to identify partners on a shared power rail. The Photon Qwiic shield uses 24 numbered and 24 named through holes on JP1. Compare the original device pin and net together to find each named counterpart.

The LuMini 8x8 has 16 edge contacts drawn as 32 copper shapes. Verify both shapes share a net and overlap before excluding the contact from the purchased BOM. Preserve both pad numbers on the guide. The data and clock paths each pass through D1 to D64. Check each path separately, including every end-of-row link.

On the LuMini rings each pair of solder pads carries two different nets. J1 is ground and 5 V. J2 is data and clock in. Follow both chains through D20 to J4 on the one-inch ring and through D40 to J3 on the two-inch ring. Verify the actual copper and paste settings in the source package before excluding the pads from the BOM. Keep all six wire connections in the guide.

To check a live ingestion run without touching older guides, use `.\.venv\Scripts\python.exe -m boards.ingestion.audit.leaders.working --since 2026-12-26T10:23:24Z`. Substitute the UTC start of the run from `builds.jsonl`. This checks completed builds started at or after that time and rejects older layouts on populated pages. It skips retries still running. Check build errors separately with the status command.

After a pinout refresh, run `.\.venv\Scripts\python.exe -m boards.ingestion.audit.leaders.working`. This reads completed refresh receipts and checks actual PDF vectors against the saved CAD and CSV rows. Append board IDs for a targeted check. Once the refresh and ingestion have both finished use `--all` to include freshly ingested boards. Investigate unexpected labels, page counts and crossings. Check the first and last page visually as well. A correct line endpoint cannot establish that the underlying electrical description is correct.

Start with the device map and the actual pad numbers, even for references beginning with U, B or E. For example, this SparkFun shield has its Arduino interface at U2 and its card socket at U4. Check the whole footprint including the unused position.

```powershell
py -3 -m boards.ingestion.eagle.contacts.working oomp_project_github_sparkfun_cc3000_wi_fi_shield_cc3000_wi_fi_shield_current U2 U4 --all-pads
```

Expect 32 and 12 positions. The R3 header has a physical NC position with no mapped symbol pin. On this card socket CD1 and CD2 both connect to ground. On the Shifting microSD board they form a switch. Preserve the net evidence when a pad label differs from its function. Keep active-low markers intact when comparing Eagle and KiCad, including the hyphen in `!ON-5V` and `~{ON-5V}`.

Check SMA edge connectors separately from SMA diode packages. On the MicroMod Asset Tracker E3 and E4 have independent centre pads and grounded shell pads. Keep each contact on its actual copper face.

### Opposite faces at the same coordinates

On the SparkFun Edison Battery Block, U2 and U3 project to 70 identical positions. The mirrored U2 footprint uses Eagle layer 1, so its contacts are on the back. U3 uses layer 16 and is also mirrored, placing those contacts on the front. Preserve both references. Include the physical positions without a mapped symbol pin and identify them separately from the 66 wired positions on each face.

```powershell
py -3 -m boards.ingestion.eagle.contacts.working oomp_project_github_sparkfun_edison_battery_block_battery_block_current U2 U3 --all-pads
```

Expect 144 surface lands, including four extra end pads on U3. Check the actual variant before applying that pattern. The OLED block has a single back connector and leaves DCIN unwired. On the microSD block, follow U1 pads 1 and 8 through U4 channels 1 and 6. Those pads carry SD data lines DAT2 and DAT1 despite the generic symbol names NC and RSV. The detect net runs from CD1 to pin 60 on both Edison connectors.

### Footprints extending past the board

Review `cad.off_board_holes` against the vendor footprint and outline. For example, Mr. Roboto U3 has four 2 mm LCD locating holes. Two centres fall at Y = 63.006 mm on a 60.96 mm high board. Keep those two in the evidence and the other two in the PCB drill schedule. A drill or rotated slot touching the board bounds stays in the schedule. Check cutouts and concave edges visually because this check uses the bounding rectangle. Preserve all source geometry.

### Raspberry Pi and Pico host contacts

Search the board elements for host packages even when a pin table already exists. RPI1, RPI2, U1, U$3, U$9 and CB1 are examples. Read the exact footprint and the schematic device. On the Pi TFT Plus, the separate 26-position JP1 and the 40-position RPI1 share nets at distinct locations. On the DPI Kippah, pins labelled SDA and SCL at the host carry the display VSYNC and HSYNC signals.

After publishing, check the guide directly against the verified Eagle pair. For example, the following command checks both the Pi TFT host and its expansion header.

```powershell
$id = 'oomp_project_github_adafruit_adafruit_pi_tft_3_5_plus_pcb_adafruit_pi_tft_plus_3_5in_current'
py -3 -m boards.ingestion.eagle.contacts.working $id RPI1 JP1 --check-guide
```

The report requires one CSV entry per mapped pad. It checks nets, relative positions after reversing the Y axis and the copper face of each surface land. It allows KiCad's active-low spelling and a coordinate spread below 0.01 mm. A single contact cannot prove the translation. Check the outline visually. Inspect unmapped lands and any errors separately. This check is for one-to-one mappings with unchanged references. A renamed reference, an intentionally hidden support tab or a repeated reference needs a separate comparison.

| Footprint | What to verify |
| --- | --- |
| PI_BONNET_THMSMT, PI_HAT_SMTTHM_SLOTS | 40 through-hole contacts and 40 S pads. Match their nets and use the actual SMD copper side. |
| PI_BONNET_SMT | 40 surface contacts. Check the two additional round 1 mm copper marks at 41 and 42 on all three marked layouts. They have no device connection, paste or net. Keep separate mounting drills in the drill table. |
| RASPBERRYPI_2X3 and 2X5 variants | Check numbered and primed pads together. On the Pi UART, TXD and RXD go to U1 pads 20 and 21. Check unused positions against the PCB. |
| PICOWBELL_DUALSMTTHM | Each of the 40 logical positions has two S and two T lands. For example, S1, S2, T1 and T2 share GPIO0. Check all 160 positions on each CB reference. |

The [layout checks](../cad/connectors/pi/working.py) require the expected physical pad names and matching paired nets. Preserve reviewed overrides. Check both the original and converted reference if an expected row is missing. Inspect the later pages of the guide and keep the board, BOM and match file hashes unchanged for a guide-only repair.

For a mirrored Eagle part, rotate local coordinates first, then reflect X and translate to the part origin. Compare a routed pad with a wire endpoint before changing the guide. On the Pi TFT 2.4 inch HAT, RPI1 uses MR270. SDA on pad 3 meets the wire at (5.285, 54.114) mm in Eagle coordinates. The KiCad presentation uses a different origin and a downward Y axis.

For mixed-side connectors check each SMD pad against its actual copper layer. The CAN Bus FeatherWing uses X2 pads 1–5 on the front and 6–9 on the back. A footprint-level side can miss all four rear pads. Run the feature audit after a generator change. When only the face changes, compare the old and new CSV rows by reference, number, name, description, net and coordinates, then verify the changed faces against the source package and the instance mirror flag.

Use `--all-pads` in place of `--check-guide` only when every physical pad is intentionally present, including unmapped lands. Inspect those lands in the result. The Edison Battery Block U3 footprint includes 70 numbered positions and four extra NC lands. Pads 29, 38, 40 and 49 have no symbol assignment. Keep the unused contacts visible. On M.2 cards compare the entire signal name, including text around an embedded active-low label such as `AUX1/DFU_!ACTIVE!/USR_BTN`.

### FeatherWing host headers

An apparently populated pin table can be missing the entire host interface. Check the vendor elements for MS1 and MS2 even if a terminal block or small header already appears. After acquisition use the read-only check below, replacing MS1 with the actual reference.

```powershell
.\.venv\Scripts\python.exe -m boards.ingestion.eagle.feather.working $id MS1
```

This compares the 28 Eagle device connections with the original PCB and reports each contact's schematic name, PCB net, other pads on that net and any pads at the same position. Coordinates here use Eagle's original axes. Check the generated board guide separately. Review coincident positions and other headers before including MS1. Keep the original anonymous net in the PCB data. Add the signal name and function under `connector_overrides` in the authored section. Keep the mounting holes separate.

Append `--draft` to the command for a read-only draft of the pin names and descriptions. The draft refuses coincident contacts. Review each proposed name, especially power labels, anonymous nets, chip selects and jumper options. Confirm that a header position marked NC by a generic symbol is actually unused. Preserve existing authored overrides. Re-run the CSV audit after publication and visually check every page that includes a new reference. Compare the original pins by reference, number, net, side and position. For an assets-only change verify identical hashes of the converted PCB, BOM and match report.

| Source package | Expected geometry and review |
| --- | --- |
| FEATHERWING, FEATHERWING_DIM, FEATHERWING_NODIM | 28 electrical contacts and two anchors per header. On a Quad check all four MS references and the separate JP rows for coincident pad centres. |
| MICROSHIELD, MICROSHIELD_DIM | Earlier host footprints on the relay and DS3231 Wings. Check 28 numbered contacts, two unconnected 2.5 mm plated P$ holes and two separate 2.54 mm unplated locating holes. Compare the drill table with both the Eagle pad and hole elements. |
| FEATHERWING_SMT2 | 56 physical lands paired as 1 and 1' through 28 and 28'. Verify both members against the same symbol pin and board net. Keep both coordinates. |
| FEATHERWING_SMT_NOHOLES | The Hallowing M4 uses 1B, 2B and so on. The M0 uses primed pad names. Host position 16 connects to D4 on M4 and GND on M0 even though its generic symbol name is NC. |

On the 3.5 inch resistive TFT Wing, MS2 uses the dual footprint. Check D9, D6, D5 and D10 via SJ1, SJ2, SJ3 and SJ4 respectively. Distinguish the routed option from the installed solder bridge state. KiCad may encode the Eagle active-low signal `!RESET` as `~{RESET}`. Verify the connected pads before accepting that spelling change.

On both Quad Wing layouts, the four MS banks occupy 112 distinct pad centres. The adjacent JP rows add another 112 physical positions. Compare coordinates before deciding that a repeated net is a duplicate. For the two RGB Matrix Wings the panel clock is on D12 for the nRF52 variant and D13 for the other layout. Check the CLK signal and each address line in the exact revision.

For the Music Maker amplifier, J1.1 goes to OUT_LEFT- and J1.2 to OUT_LEFT+. J2.1 goes to OUT_RIGHT+ and J2.2 to OUT_RIGHT-. The speaker negatives are amplifier outputs. For the headphone version, compare X1 pad names, the symbol mapping and JP2/JP4 against the audio nets. Do not transfer the amplifier terminal order to the headphone design. On the DS3231 Wing, JP3 is the Feather battery connection and JP5 reaches the separate CR1220 backup net at IC1 pin 14.

On the two small Adafruit Relay FeatherWings the X2 contacts, in pad order, are NO, COM and NC. Verify that the rotated footprint aligns with the silkscreen and that N$28 connects X2.3 to O1 on the relay. For the latching version describe set and reset states. A loss of coil drive does not identify its last state. The converted one-pin references are SET0, UNSET0 and VBAT0. On the Power Relay Wing, JP1 pads 1–3 are NC, COM and NO. Trace JP2.1 through R1 to the base of Q1. Include all 32 contacts across MS2, JP1 and JP2.

#### Checking auxiliary contacts

For a pinned Eagle pair, trace single pads, connectors and both sides of solder links before writing overrides. The following read-only examples check the source hashes, then compare package pads with gate and pin connections on the schematic.

```powershell
py -3 -m boards.ingestion.eagle.contacts.working oomp_project_github_adafruit_adafruit_power_relay_feather_wing_pcb_adafruit_power_relay_wing_current JP1 JP2 R1 Q1 'U$1'
py -3 -m boards.ingestion.eagle.contacts.working oomp_project_github_adafruit_adafruit_neo_pixel_feather_wing_pcb_adafruit_neo_pixel_feather_wing_current JP1 SJ20 IC2 JP3 --chain LED1 DI DO JP3 1
```

Check the net, pad number and other contacts on each net. An unmapped pad needs review. A mapped pad with no net may be a real unused contact. Check the footprint before excluding either. Contact coordinates here are in the original Eagle frame. The command stops on ambiguous mappings or inconsistent nets. A solder bridge footprint can show the design default. Its physical state on an assembled board requires separate evidence.

For serial pixels, give the first reference, input and output symbol pin names, then the exact final reference and pad. Check the driver separately. The NeoPixel Wing connects D6 through SJ20 to JP1 and the IC2 input. Follow IC2 output to LED1. Expect 32 steps ending at LED32 and JP3. The route includes LED6 → LED25 → LED26 → LED7. Investigate branches or loops before claiming a sequence.

On the Ethernet Wing, keep the twelve X1 package contacts distinct from cable positions. Verify the two separate anchors and compare JP1.3 controller reset with JP2.13 host reset. On the OLED Wing, check four CONN1 contacts and the separate grounded MT1 and MT2 tabs.

For the [Ultimate GPS FeatherWing](../../config/part_details/oomp_project_github_adafruit_adafruit_ultimate_gps_feather_wing_pcb_adafruit_ultimate_gps_feather_wing_current/working.yaml), check all 53 contacts. JP3.1 is GPS RX, linked from host TX by SJ3. JP3.2 is GPS TX, linked to host RX by SJ2. JP1.4 reaches the Q1 gate and controls GPS power. JP2.1 leads to host enable. Verify GPS reset on JP1.1 and the host reset on JP4.10 on opposite sides of SJ1. Include the antenna feed, both ground pads and TP1 on the coin-cell backup rail.

- On [Joypad rev C](../../config/part_details/oomp_project_github_adafruit_adafruit_joy_featherwing_pcb_joypad_feather_wing_current/working.yaml), SJ1 to SJ7 all lead to IC1 PA04. They are optional routes from different host pins. Keep those nets separate.
- On the [MIDI FeatherWing](../../config/part_details/oomp_project_github_adafruit_adafruit_midi_feather_wing_pcb_adafruit_midi_feather_wing_current/working.yaml), use the converted references MIDIIN0 and MIDIOUT0. Check both sets of five numbered pins and four shell lugs against the Eagle nets. X1 and X2 are alternative 3.5 mm sockets at the same centres as the DIN connectors. Keep both sets of footprints visible and explain the assembly alternatives. Only the output jack grounds pad 1. Verify 56 rows across four pages, including 28 MS1 positions. A guide with 38 rows is missing the DIN sockets even if every PDF opened.
- On the [Power Relay Wing](../../config/part_details/oomp_project_github_adafruit_adafruit_power_relay_feather_wing_pcb_adafruit_power_relay_wing_current/working.yaml) use MS2. JP1 is the output terminal. Check the rotated contact coordinates against the NC, COM and NO silkscreen and the schematic pole before describing contact states.
- On [NeoPXL8 M0](../../config/part_details/oomp_project_github_adafruit_adafruit_neo_pxl8_pcbs_adafruit_neo_pxl8_m0_wing_current/working.yaml) and [M4](../../config/part_details/oomp_project_github_adafruit_adafruit_neo_pxl8_pcbs_adafruit_neo_pxl8_m4_wing_current/working.yaml), check NEO_OUT as well as both RJ45 connectors. The two revisions have different host jumper routes. Keep the data lines labelled as LED channels.

### Plated clip contacts and probe pads

For the Adafruit `PCB_ALLI` and `PCB_ALLI_LONG` packages, check the SEWTAP device, single plated P$1 and 3.2 mm drill. Keep the contact in the pin guide and out of the purchasing list. Look up each pad in both Eagle files. The Hallowing M0 assigns TP3, TP4, TP28 and TP29 to A2, A3, A4 and A5. The M4 uses A5, A4, A3 and A2 in that order. On Crickit, TP30 and TP32 are CAPTOUCH1 and CAPTOUCH2. The numbers alone do not identify the channel.

On the 5x5 NeoPixel Grid BFF, trace TP1 on N$25 to LED1 DI and TP2 on N$26 to the diode anode. Retain the original net strings and add the electrical role in the pin description. Verify the rectangular and signed test pads against the actual lands. A package name containing 1X3MM need not describe its pad size. On the DVI Sock verify both polarities of each of three data lanes and the clock plus two ground test pads.

Compare the saved BOM before and after any feature correction. Each removed reference needs matching footprint and pad evidence. A two-pad SMT-JUMPER_2_NO_NO-SILK can be named BUZZ0 or JP1. Check both 0.635 by 1.27 mm lands. A 2X3_POGO with six drilled connector pins or QFN-24-TESTING with an installed IC remains a component candidate.

### Plated contacts on wearable boards

Check the footprint, value, pad type, number and drill against the original package and inspect the connected signal. These contacts belong in the pinout and remain on the board. Omit them from purchasing and assembly. KiCad can append a numeric suffix to a package name or change a reference such as 3V3IN to UNK3V3IN0. Use the converted names in overrides and preserve the original spelling in the evidence.

| Package | Eagle pad | Drill | Example |
| --- | --- | ---: | --- |
| SEWINGTAP_0.5 | TAP | 1.2 mm | [Flora lux sensor](../../config/part_details/oomp_project_github_adafruit_adafruit_flora_tsl2561_lux_sensor_pcb_adafruit_flora_tsl2561_lux_current/working.yaml) |
| SEWINGTAP_2.0 | P$1 | 1.5 mm | [Flora GPS](../../config/part_details/oomp_project_github_adafruit_adafruit_flora_ultimate_gps_adafruit_flora_gps_current/working.yaml) |
| SEWALLI | P$1 | 3.2 mm | Gemma M0 PyCon |

On the lux sensor keep both SDA pads and both SCL pads. Confirm the address selector by geometry. The SJ_2 package here has three SMD lands for ground, ADDR and 3.3 V. The GPS has seven sewn positions plus the U.FL lands. Check the original contacts and FB1 before labelling the anonymous power input net.

### Filenames differing only by case

Check the Git tree at the inspected revision. Compare exact paths and the SHA-256 of each file using the pinned raw URLs or Git objects. A case-insensitive working directory cannot establish how many files Git contains. The importer prefers exact companion paths and flags case collisions for review. If the board bytes match, the schematic is the same and no other design evidence differs, select the spelling matching the schematic and record the other spelling as an exclusion. If content differs, review each pair independently.

For the SparkFun switched LilyPad coin-cell holder, the two upstream board names differ in the capital F of SparkFun. Both v13 files have identical bytes and share the Sparkfun sheet. Keep both existing IDs for compatibility. The verified source report lists these under `identical_pcbs`. Report separate counts for verified IDs and `distinct_pcb_hashes`. Equal PCB hashes alone do not establish equal assemblies or firmware. The four sewable contacts are board copper. Check both pairs against S1 and battery negative before labelling them.

### Test fixtures and mechanical plates

Review even when a jig has screens or an apparent product ID. The [SHTC3 bottom jig](../../config/part_details/oomp_project_github_sparkfun_spark_fun_humidity_sensor_shtc3_shtc3_breakout_bottom_jig_current/working.yaml) includes reused GPS-RTK and DEV-14566 text. Its Flying Jalapeno controller, two switches and 126 wired contacts identify the test circuit. The middle and top plates have no signal contacts. The [sensor](../../config/part_details/oomp_project_github_sparkfun_spark_fun_humidity_sensor_shtc3_shtc3_breakout_current/working.yaml) has SHTC3 at U1 and 32 wired contacts. The shared README lists a SparkX revision and a SparkFun revision whose store links now reach the same page. Check the revision and board logo before assigning the sensor product.

Inspect the elements, schematic and wired contacts of each jig layout in a mixed repository. In [Qwiic GPS-RTK](https://github.com/sparkfun/Qwiic_GPS-RTK/tree/d4f7a0d1130eb3352325d8a333c648e706525aac/Hardware), U1 is a NEO-M8P on the receiver. BottomJig has a distinct controller, switch IC, pass/fail LEDs and its own schematic. Keep the test circuit separate from the receiver and its store listing. TopJig and MiddleJig have zero Eagle signal contact references and no schematics. Record those mechanical plates in the packet exclusions. A product graphic or a named signal with no contact references is insufficient evidence of a circuit.

### Different Eagle filenames

Keep exact vendor spelling. For the [HMC5883L compass](../../config/part_details/oomp_project_github_adafruit_adafruit_hmc5883_mag_compass_sensor_pcb_adafruit_hmc5883_l_compass_current/working.yaml), the board is `Adafruit HMC5883L Compass.brd` and the vendor sheet is `Adafruit HMC5883L Compas.sch`. Preserve that spelling in `project_schematic_path` and the manifest URL. The verified pair had 18 matching packages, 11 signals and 43 explicit pad connections. U$7 is a board-only logo. A one-letter difference still needs a connectivity check at the pinned revision.

When a board lacks a same-name schematic, read the inspection's `eagle_schematics` inventory. For older packets without this inventory prepare a fresh packet in a separate directory. Verify the upstream Git revision still matches. Inspect the vendor README, package references, values and wiring. Only select a schematic from the same inspected tree. A similar filename alone is insufficient.

If the inspected tree has **no Eagle schematics**, look at the XML before making a decision. SparkFun's Big Red Box Proto Board (DEV-13317) has 1,488 isolated through vias and six pieces of artwork without component pads. For this specific type of prototyping board, set `board_only: true` under the exact board path in `overrides` and explain the inspection in `note`. The importer checks for one distinct through via per signal and zero component pads, then pins the reviewed hash. Recheck the original hash, via count and board outline after KiCad PCB import. Report the absent schematic explicitly. Do not invent components, connector names or a schematic. A populated PCB, routed signals or a missing tree inventory still require review.

For a reviewed via array, compare the plated field on the three printable sheets with the copper layer and check every mechanical drill. The map checks relative via positions and drill diameters against Eagle after flipping the Y axis. A header-only pin CSV and BOM are expected on a bare array. If an enclosure footprint appears as an unmatched component, inspect the package first. For the Big Red Box, E$1 has ten unplated holes and no electrical pads. Use a board-specific `project_board_features` entry with the exact converted library ID and re-run matching. Confirm that all six graphics and mechanical references are excluded and the mounting holes remain visible.

An example of **different filenames** from the SparkFun trace antenna breakout follows. Keep the other packet fields and record the evidence under `note`.

```yaml
overrides:
  Hardware/nRF2401A-Trace.brd:
    schematic_path: Hardware/nRF2401A-Trace-v13.sch
```

The helper retrieves both XML files at the inspected commit. The installed package references and footprints must agree, as must every named signal with its set of connected pads. Supply symbols without physical devices and copper-only signals without pad connections do not count. A failed comparison needs manual review. Do not substitute a similarly named schematic or use an unreviewed override. Verify `project_schematic_path`, `project_review_notes` and the `working.sch` URL and hash in the downloaded manifest. The downloader repeats the connectivity check before publishing.

For Adafruit DVI Breakout product 4984, the PCB and differently named schematic agree on 12 packages, 21 signals and 62 drawn contacts. Record the following differences explicitly when they occur.

- A blank-value, PCB-only element can be artwork if its package contains only drawing primitives. Verify it visually or inspect the XML. A pad, SMD or hole disqualifies it. Here U$6 is the logo and U$73 is the revision marking.
- The four additional X1 ground contacts correspond to an unplaced `SHELL` gate with `addlevel="request"` and numbered `GND@` power pins. The helper requires the complete matching set and an explicit ground connection on the same connector. Describe these as PCB connections absent from the drawing. Never discard arbitrary ground differences.

### Repositories already in config

The ordinary importer skips an entire repository when one definition already exists. Inspect remaining TODO rows even after queue exhaustion. For example, the LSM6DSOX repository contained separate DSOW Rev B and DSOX boards. Checking its repository name alone missed DSOX.

1. With the supervisor stopped, use `py -3 -m kicad_agents.project_import_agent prepare --repository <owner/repo> --run-root <unique-directory>`. Read the inspection, all local definitions and manifests, and the upstream product evidence.
2. If every selected current board is represented, run `py -3 -m boards.ingestion.reconcile.working --inspection <inspection.yaml> --verify-only`. This checks existing source hashes and marks the repository ADDED. It records line-ending-only differences separately and never rewrites local originals.
3. If there is a distinct missing board, replace `--verify-only` with `--add "<exact upstream path including extension>"` for every missing design. The tool requires the complete set and rejects changed existing files, ambiguous or excluded designs. Review exceptions individually.
4. Check the result and `verified_existing.yaml` in the printed directory, run both importer checks and confirm the new ID enters the source queue. A successful reconciliation can add zero boards.

The source worker reads completed `result.yaml` packets under `import_runs` and `serialized_imports`. Run it once, or use `--follow` while importing. Exclude IDs being edited by another worker with repeated `--exclude <id>` arguments. Use `--only <id>` for a targeted retry.

```powershell
.\.venv\Scripts\python.exe -m boards.ingestion.sources.working
```

It verifies the definition against the packet, downloads the inspected commit into a staging directory, preserves available upstream documentation and checks the source hashes. Review all warnings and errors in `source_intake.jsonl`. Existing sources are verified without replacement. A manifest without matching YAML needs manual reconciliation. The follower checks for `stop_sources` in the state directory between sweeps. After a requested stop confirm exit and remove that signal before resuming.

### Product evidence

For multiple variants, compare the individual board paths, footprints, circuit and dimensions with the vendor table. SparkFun BMA400 uses U1 on both designs. The 25.4 mm square board maps to [21208](https://www.sparkfun.com/products/21208) and the 7.62 by 19.05 mm Micro maps to [21207](https://www.sparkfun.com/products/21207). Check each silkscreen layer separately. Both ATtinyx16 Eagle boards contain tiny1616 text, but one copy is on backup layers. Avoid assigning a variant by filename or a shared QFN package alone.

If the only harvest finding is `Board family is missing from the source`, inspect the vendor page, README, PCB and schematic. After confirming the actual devices, use `--confirm-candidate` on the review helper for both preview and apply. This requires a single linked SKU, one candidate, and the same repository, revision name, format and file path in the candidate and previous project. It records the board product link while leaving the original harvest and its category decision alone. For example, [5956](https://www.adafruit.com/product/5956) has MAX3421E at U1 and a USB host legend. An unrelated IoT Button text item appears in the file. [5937](https://www.adafruit.com/product/5937) has BNO055 at U$5 and BMP280 at U1.

Check the destination title and actual device after redirects. Classify a missing shop page separately from a missing board source. Record the check date, response and discrepancy in `project_review_notes` when a historical URL fails or points to a different design. Keep the original SKU if the pinned files prove its identity. Never change components to match a replacement listing. Keep the original link for search history and avoid suggesting it as a purchase link.

- The [MPU-9150 breakout](https://www.sparkfun.com/products/11486) redirected to an ICM-20948 design during review. A successful HTTP response alone cannot verify identity.
- For [SparkFun BOB-19389](https://www.sparkfun.com/products/19389), the banner caption still names ICS-40180. The vendor version table, board U3, schematic and product page identify SPH8878LR5H-1. Log the discrepancy with the reference designator.
- Check revision markings on both files. The A111 breakout marked v11 corresponds to SEN-16826 in the vendor version table. A board family alone cannot distinguish that revision from SEN-15577.

The worker checks the saved upstream README before the first build. It prefers accepted harvest records matching provider, repository, design path, format and Git ref. For a single-board repository with a single product ID it can also use an explicit vendor purchase banner. It preserves the product title and URL without guessing a board category. Look in the source receipt's `product` field for IDs, evidence and action. The worker skips authored product associations and leaves already published boards for review.

If a worker handed over an unpublished source package without an acquisition receipt, read its definition, manifest and import result. Confirm the original owner finished. Use the source worker with `--adopt <id> --only <id>` after stopping the source follower cleanly. Verify that the receipt has `adopted: true`. This checks every saved file against a fresh download of the same inspected revision and can add missing upstream documentation. It refuses changed CAD or already published boards. Do not change a receipt by hand.

Review unresolved links against the schematic title, PCB markings and product records. A README may link accessories or several variants. The DSOW Rev B and DSOX designs share a README pointing at products 6573 and 4438. The accepted harvest for 6573 identifies DSOW Rev B, so do not give that link to both. Preserve uncertain associations as review items. When a definition and an original manifest disagree on source extensions, check the saved filenames and format before updating the definition. Legacy Eagle definitions sometimes list KiCad output extensions.

For SparkFun, look at the product caption beneath the lead photo. A single design and its panel can describe one product. A kit with several usable designs needs review. The product URL and printed SKU should agree after stripping leading zeroes. If there is no SKU, require an exact heading and caption match plus a matching numeric photo filename. A conflicting image number is a reason to check the source manually. The LED Tactile Button Breakout README, for example, links product 10467 but names a 09110 joystick image.

For already published boards, check the exact revision, original README hash and proposed product against the PCB. An older photo may be reused. For example the RTK Express photo starts with 18019, while the caption and both purchase links identify GPS-18442. The Joystick Shield Kit caption and link agree on DEV-09760 despite an image named 09895. Never infer the SKU from the image alone.

For a verified addition after publication, acquire the board lock, confirm the definition and published records still agree and preserve the generated CAD section. Check `can_resume(id, commit)` before and after updating the records in `config/part_details`, `parts_source` and `parts`. Log the ID, commit, reason, product mapping and verification result in `product_reviews.jsonl` under the local state directory. The status command counts verified reviews for the current revision. Use the source audit for actual coverage across all definitions.

Use the [review helper](products/review/working.py) for a completed board with no existing product. Read the PCB legend, schematic, README and vendor product page before selecting the number. Set the variables to the complete board ID, inspected Git commit, numeric vendor ID, vendor title and specific evidence. The first command previews the changes. After checking the preview run the second.

```powershell
.\.venv\Scripts\python.exe -m boards.ingestion.products.review.working $id $commit $number $title $reason
.\.venv\Scripts\python.exe -m boards.ingestion.products.review.working $id $commit $number $title $reason --apply
```

The helper requires a link to that product in the pinned vendor README. It automates the lock, record checks, update and logging above. For the LSM6DSOX design the board legend, U$2 value and schematic device all identify the X version, which [Adafruit identifies as 4438](https://www.adafruit.com/product/4438).

### Example of separating related products

Use the vendor's named order links and check each layout against its source file. For Adafruit's FeatherWing prototyping family, count the FEATHERWING devices on the schematic and compare their MS positions in the PCB. Counting symbols alone leaves both Quad boards ambiguous.

| Source design | Position evidence in the PCB | Product |
| --- | --- | --- |
| Proto FeatherWing | One position | [2884](https://www.adafruit.com/product/2884) |
| DoubleWing | Two positions | [2890](https://www.adafruit.com/product/2890) |
| TripleWing | Three positions | [3417](https://www.adafruit.com/product/3417) |
| QuadWing 2x2 | Two distinct X and two distinct Y coordinates | [4253](https://www.adafruit.com/product/4253) |
| QuadWing | Same X and four distinct Y coordinates | [4254](https://www.adafruit.com/product/4254) |

The same README mentions 2830 and 2886 as separate headers. Exclude those accessory links from board assignments. The FEATHERWING_DIM footprint includes through-hole pads connected to board signals. Keep it for matching review even though its name mentions dimensions.

## Build and verify

For ingestion only, finish after the source, reference, layer and schematic checks below. Once source acquisition has finished, use a single pass with `--resume` and omit `--follow`. Keep existing studio files and production exports in place. Do not queue a full pass after an ingestion-only request. A timed full build for one specified board applies only to that board.

For the acquired IDs in this run, use one local publishing process. It keeps the component catalogue available between boards. On the first build the catalogue can take minutes to load. Do not launch another copy when the matching log is quiet.

```powershell
$env:PYTHONUTF8 = '1'
.\.venv\Scripts\python.exe -u -m boards.ingestion.publish.working --resume --follow
```

Omit `--follow` for one pass. Repeat `--only <id>` for specific acquired boards or `--exclude <id>` to leave another owner's boards alone. Use `--first <id>` to check a corrected board before continuing the rest of the queue. This changes the order only. Set `stop_builds` under the state directory to finish the current board and exit. Confirm exit and remove the signal before restarting. Archive the error and its cause in the ledger.

Use `--resume` after an interruption to audit prior successful reference passes for the same upstream commit. It compares inputs with both published YAML copies and validates the source files, references, PDFs, PCB layers and schematics on disk. Missing or stale evidence falls back to the normal guarded build.

After a targeted matcher change, use `--resume --rebuild-first <id>` for each affected board. This bypasses the earlier completion receipt for those IDs, then runs the normal stage change checks. Unchanged conversions can still be reused. Compare hashes of the original and converted PCB, removed references, pin rows and matching reasons. Review production exclusions and page previews. Use plain `--first` when only queue order should change.

Before the manufacturing and Blender pass run `py -3 -m boards.ingestion.audit.promotion.working` on completed references. Pass one or more IDs to narrow the check. The report compares pinned source files and the published source manifest with the conversion receipt. It checks the board README and the files in original_converted, oomp and presentation against the last publication hashes. Investigate missing, edited or unrecorded files before spending time on a render. Keep local work intact. Recheck any boards that completed during the audit. These are checks of the saved files. The publisher checks generator versions and workbook inputs separately.

After the reference publisher exits, run `.\.venv\Scripts\python.exe -u -m boards.ingestion.publish.working --full --resume`. For a long unattended run add `--reserve-gib 8` to stop before the next board when the project volume has less than 8 GiB free. This optional threshold applies between boards. It does not bound the working space of an individual build. Exit code 3 leaves the next board pending. Check space, then repeat the resume command.

An earlier full receipt must include the electrical report, studio image and exports. The worker rechecks hashes, production files, assembly coverage against the converted PCB, the saved workbook stages and the KiCad export signature. A reference-only run cannot satisfy this check. If the first KiCad export stopped after the studio and production package was published, the resume worker checks the unchanged source, settings, README, output hashes and workbook inputs before retrying just the export and publication checks. Keep the local workbook cache for restart. `--rebuild-first <id>` bypasses this shortcut for that board. Omit `--resume` for deliberate regeneration after changing policy, templates or generation code.

The local worker matches the inspected revision and source hashes, runs the standard board build, validates reference files and PDFs, then generates and audits all enabled PCB layers and available schematic sheets. Check `builds.jsonl` and `board_logs/<id>.log`. A successful `assets_checked` event covers this pass only. Check for a ready outline and verified schematic. Log a missing schematic separately when upstream has no source. A layer count includes blank plots.

When Blender and manufacturing exports are requested, schedule `--full` separately for the requested IDs. Check the actual studio image, interactive pages, STEP outputs, ERC and DRC files before declaring full completion. A manifest alone does not establish that the board passes electrical checks. Avoid overlapping a full pass with another build for the same board.

For a saved full build, run `.\.venv\Scripts\python.exe -m boards.ingestion.audit.working <id>`. It checks the exports against their recorded hashes, reads the STEP headers and PNGs, checks HTML structure and assembly CSV headers, tests the Gerber ZIP and reports DRC and ERC findings. Open the pages and inspect the render separately. Count purchased components from `presentation/bom.csv`. The matcher can also assign OOMP IDs to mounting holes. Report the physical component count, unresolved references and model coverage separately. In the TRRS example two mounting holes and a header matched, but the physical BOM has just the header and an unmatched jack.

Before suggesting an override, compare the original footprint's numbered pads, connection types and pin functions to the OOMP record. The PJ-332A on the Adafruit TRRS board has four SMD pads, two through-hole contacts and two separate locating holes. The generic surface-mount TRRS record documents five pins. Leave the jack unmatched unless an exact electrical and mechanical match is evidenced. Do not substitute a 3D model based only on the connector name.

Check unusually high header counts even if the matches are accepted. SparkFun's large solderable breadboard originally reported 151 header matches. The PCB has 131 commoned strips, ten commoned power rails, six optional ground straps and four rail ties. The schematic explicitly describes the straps and ties. Use [board-specific feature reviews](../../config/part_details/README.md#review-prototyping-holes) with the exact references, matching footprint and evidence. Preserve the four terminal footprints JP146 through JP149 for separate component review. A shared net alone does not establish that a header is absent.

The TRRS pilot took 23 minutes 23 seconds for the full pass on a memory-constrained workstation. Production took about 7 minutes, KiCad board images 4½ minutes and Blender 4½ minutes. This is one timing sample. Check CPU activity and timestamps before diagnosing a stalled build. KiCad reported two mounting-hole pads inside their own keepouts, 20 DRC warnings, 24 separate footprint errors and no unconnected pads. The schematic had six warnings and no errors. Keep the findings visible for review. Never suppress them to make an import pass.

For each assigned board read the definition and original manifest. Check product association and licensing. Preserve untouched CAD bytes and authored decisions above the generated block. Use `.\make.bat <id>` for conversion, matching and the reference package. Use `.\make.bat <id> --full` for remaining manufacturing, Blender, interactive and CAD outputs. Use `--assets-only` only when existing conversion and match inputs are current. Respect the local publication ledger.

Compare the drill table to the source. SparkFun uses `STANDOFF-ELECTRICAL` with one plated P1 contact, sometimes on its own strap net. Keep its position, diameter and net evidence even when the board has no fitted electronics. In the SIK DIP board, the four independent standoff nets lead to individual tie points. The 60 five-hole rows and four 29-hole rails are bare copper. A verified empty BOM is appropriate there.

For MCP use [the server guide](../../mcp_server/README.md). The standard PCB audit checks five common layers. Explicitly request `--layers all` for full coverage. Eagle imports can expose sixteen enabled copper layers for a two-layer board. Report enabled layers, routed layers and blank plots separately. Do not fabricate schematic evidence for a PCB-only project or invent a missing outline for a design block.

Review the connector guide against the original board signals and schematic device pad mappings. On [the LSM6DSOX](../../config/part_details/oomp_project_github_adafruit_adafruit_lsm6_dsox_pcb_adafruit_lsm6_dsox_current/working.yaml) both JST_SH4 sockets have four circuit contacts and two mechanical tabs. The schematic maps MT1 and MT2 to MT, and the PCB has no net on either tab. Keep those pads visible. Use `connector_overrides` with string pad numbers to describe them as mounting tabs. Verify regulator input and output against the actual device pin map before giving voltage descriptions. Refresh the reference package and check every page, the CSV and both published YAML records. Keep original names, positions and net labels intact.

### Timing one board and reviewing its render

When comparing passes, pick the next verified source with no existing build. Use the same ID for both invocations. Stop the regular publisher between boards first. Time each invocation separately and save its file count under `oomp_normalized` before starting the next one.

```powershell
Measure-Command { .\.venv\Scripts\python.exe -u -m boards.ingestion.publish.working --only $id --reserve-gib 8 }
if ($LASTEXITCODE -ne 0) { throw 'Check the reference log before continuing' }
Measure-Command { .\.venv\Scripts\python.exe -u -m boards.ingestion.publish.working --only $id --full --reserve-gib 8 }
if ($LASTEXITCODE -ne 0) { throw 'Check the full build log' }
.\.venv\Scripts\python.exe -m boards.ingestion.audit.working $id
```

On the [MyoWare LED Shield](../../parts/oomp_project_github_sparkfun_myo_ware_led_shield_myo_ware_led_shield_current/README.md) the reference pass took 115.7 s and generated 72 normalized files. The full pass reused conversion, reran extraction and matching, and added 648.0 s for a total of 211 files. Production took 244.3 s, assembly 12.3 s, KiCad images 41.5 s and Blender 123.2 s. This two-pass measurement includes two command launches and repeated checks. A single cold full build can take a different amount of time.

Read `presentation/coverage.json` alongside `bom.csv`. Count placements by side and inspect the studio image against both PCB drawings. Here three headers are on the front and eight placed parts are on the back. The absent LED bars, USB connector, resistor and two ICs are unmatched. A zero `missing_model` count only describes the matched parts. Check the board outline against the dimensioned page too. The studio preview has square corners where the source has arcs. Report the incomplete assembly and keep the production and electrical warnings visible.

### Checking terminal and socket order

- For the [Qwiic Quad Relay](../../config/part_details/oomp_project_github_sparkfun_qwiic_quad_relay_qwiic_quad_relay_current/working.yaml), trace J5 through J8 to K1 through K4. Terminal pads 1, 2 and 3 connect to relay pads 3, 4 and 2 respectively. Verify the NO, COM and NC symbols and both silkscreen legends. Explain which contacts close with the coil on and off. J9 is an AVR programming pattern with 0.508 mm drills. Keep the six contacts in the guide and out of the physical BOM.
- For [Shifting microSD](../../config/part_details/oomp_project_github_sparkfun_shifting_micro_sd_shifting_micro_sd_current/working.yaml), JP1.4 and JP1.6 have anonymous nets. Follow U1 channel 3 to card SCK and channel 1 to card select. Describe the host and socket from the same perspective. Keep card detect separate from SPI and verify the TP1 probe against U2 output.
- For [Mag Jack](../../config/part_details/oomp_project_github_sparkfun_mag_jack_breakout_mag_jack_breakout_current/working.yaml), JP1.6 through JP1.13 reach J1.8 down to J1.1. JP1.1 reaches both shield pads. Use the symbol and nets to identify the LED pairs. The cable contact arrangement needs independent evidence.

### Solder jumpers and test contacts

For SparkFun `SJ_3`, verify three numbered SMD lands and the schematic device before treating it as a solder selector. For `SJ_2S-NOTRACE`, look for two lands. Excluding a copper selector from the physical BOM does not establish which way it is bridged.

For an Eagle `TP` reference with `PAD.03X.05` or `PAD-1.5X2.0`, confirm a single SMD pad named `P$1` and check the schematic test point. The original component value can be misleading. On [Feather 32u4 Bluefruit LE](../../config/part_details/oomp_project_github_adafruit_adafruit_feather_32u4_bluefruit_le_pcb_adafruit_feather_32u4_bluefruit_le_current/working.yaml), both TP2 and TP3 carry the value SWDIO. The actual TP3 net is FCTRYRST at U1 P0.16. Keep the component value unchanged, record the discrepancy above the generated block and use the verified net for the pinout. Include useful test contacts through `connector_overrides` while excluding them from purchased parts.

For an unmatched `SJ` or `JP` reference, inspect the original package's land count, land type and numbering. Check the actual footprint after conversion as well. A two- or three-pad solder bridge consists of exposed copper, while a removable jumper header can require a purchased part. Avoid reference-only exclusions. SparkFun's `PTH-JUMPER-NC_BOTTOM_NO_SILK` has two plated contacts and a separate unconnected underside copper link. Preserve its net descriptions.

The Qwiic RFID board's J8 is a six-contact programming test pattern. Its drill diameter is 0.508 mm. Do not match it to a fitted header by pitch alone. Keep it on the connector guide with `connector_overrides.J8.include` set to true. Check the actual CSV and later pages of the PDF. The default test-point filter can omit all six contacts from the first preview. After correcting the matcher, compare the saved match reason with the BOM, production exclusions and pinout. Recheck the PDF pages and source hashes.

Cross-check the pin table against the original footprint names. A `JP` prefix can also name a fiducial or pair of solder lands. Confirm that fiducials disappear from the table while their copper still exists in the board. Preserve genuine unpopulated header positions and user-selected access points. Use `--assets-only` when the only correction is to a connector description or visibility, then compare the remaining CSV rows and net names with the previous copy.

### Zero physical matches

Count purchases from `presentation/bom.csv`. On the [Beefcake Relay Control Kit](../../config/part_details/oomp_project_github_sparkfun_beefcake_relay_control_kit_spark_fun_beefcake_relay_control_kit_current/working.yaml), the four matches in `oomp/matches.json` are unplated holes. All nine physical component rows are unresolved. D1 and D2 share the DIODE-1N4148-KIT footprint. The Eagle values and product IDs distinguish a 1N4148 (DIO-08378) from a Zener (DIO-13313). Do not propagate a part identity from footprint text alone.

Verify relay contacts independently. Here K1 connects NC, NO and MAIN to J1 pads 1, 2 and 3 respectively. The common terminal is at one end. Verify signal order separately on each design.

### Electrical contacts and mechanical drills

Eagle uses `P$` for automatically named pads. Cross-check the package pad against the part's selected library device and its `connect` mapping in the original schematic. A two-lead axial resistor, reed switch or six-pin pogo connector can have only `P$` pads. If the drawing shows drills there and the component is absent from the BOM, inspect `_mounting_hole_records` in the KiCad processor. Keep the original pad names. Only treat a pad as a shell or mounting contact when its footprint and layout support that conclusion. Examples include the four grounded shield tabs on the DVI board and two extra anchors on a FeatherWing.

When a source reference is absent from the BOM, check both converted files before marking it missing. The Qtechknow sensor board's `1_R1` became `UNK1_R1` in both the KiCad PCB and schematic. Its footprint and 10 kΩ value agree with the original. Use the actual converted reference for match decisions. Do not strip prefixes automatically or rewrite vendor files.

For [SparkFun Proto Pedal](../../config/part_details/oomp_project_github_sparkfun_proto_pedal_proto_pedal_current/working.yaml), compare the PCB and sheet notes with [the manufacturer's assembly guide](https://learn.sparkfun.com/tutorials/proto-pedal-assembly-and-theory-guide/prototyping-with-the-proto-pedal). The design has a DIP grid, additional unconnected prototyping pads, paired off-board potentiometer wiring and power access. The two groups JP6 and JP9 carry GND, VCC and VAUX. Use `connector_overrides` to keep their pinouts visible even when those access pads are excluded from purchased components. The order link for the chassis belongs to a separate product.

Confirm the published source hashes, CAD evidence, both READMEs, contact sheets, images and links. Visually inspect drawings, dimensions, connector numbering and the assembled board. Record unresolved components and ERC/DRC counts even if an export exits successfully. Keep blocked projects in the ledger and continue independent work. Only the coordinator should refresh shared navigation, reports and the search index.
