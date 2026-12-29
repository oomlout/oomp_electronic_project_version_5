# Catalogue expansion

**For new boards start with [source intake](../source_check/README.md).** The supervisor below launches conversion, matching and generation. Keep it stopped during collection. Use the acquisition receipts and identity evidence without replaying the production ledger. This page covers the separate production and repair phases.

Use the pinned plan in `data_not_in_git/next_catalogue`. Run the supervisor in the isolated copy while a full build owns the primary checkout. Confirm the active process and lock first. A second supervisor cannot join a running queue.

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\data_not_in_git\next_catalogue\resume.ps1
```

The first batch contains five pilots. Later batches contain at most 25 entries. The supervisor reads the immutable plan in order, then checks other layouts from the cached repository trees. To resume at batch 3 use `-First 3`. To limit a diagnostic run add `-Last 3`. The optional `-Retry` flag retries failures. Resolve any previous mismatch or proof drift first. Leave the original definition and all working files in place.

## Evidence and ownership

Read `expansion/README.md`, `ledger.json`, `failures.json`, `batch_events.jsonl` and the latest per-board log under `expansion/logs`. Stage events are appended to `events.jsonl`. Source review and board verification have separate locks. The acquisition process may be waiting until GitHub's stated reset time. Check `logs/input*.txt` before starting another request. Keep temporary directories outside tracked output.

* A receipt identifies a pinned revision, board path and project ID. Check the plan hash and file manifest before retrying. Recheck origin, revision family, board bytes and both short and long IDs. Retain attribution and review hardware licensing separately from firmware licensing. A local analysis decision grants no publication approval.
* Keep KiCad and Eagle imports separate. The stable CLI handles native designs. The development CLI handles Eagle project import. Test legacy Eeschema 4 from its own cache, project file and original sheet. Reject incomplete hierarchies, missing symbols, ambiguous component references, unknown transforms and empty exports. Compare all connected pin groups against PCB pads. Preserve original bytes and record legacy project and zone-fill warnings.
* A successful conversion must include real footprints. The QMC6310 pilot demonstrated how a zero-footprint parse can leave an apparently valid board. Compare the original and converted footprint, pad, geometry and routing evidence. Keep the distinction between isolated contacts, unconnected pins, traces and unexplained copper in the report.
* Review a component group against pin names and shared nets. Compare repeated sheet instances by parent UUID. Keep indicators, bias and bypass circuits inside their parent where justified. A supply block must identify a regulator or power path. Group removable headers by interface and function. Treat unqualified footprints and nominal passive values with extra ratings as candidates.
* Store the exact pattern, nodes, membership and edges in the board's `functional_blocks.yaml`. Read `working.yaml` and `original/source_manifest.yaml` before editing. A generated provisional profile can be regrouped with `recheck.regroup` in the staged workspace. Check the current proof first. The old receipt and machine proposal are retained in `expansion/amendments`. Never reallocate a published ID.
* Check that every electrical terminal belongs to one leaf, each diagram link carries a real shared net, the square covers every module and the reference, PDF, interactive viewers and MCP layers are present. Confirm the MCP lookup by board, circuit and terminal. Review `expansion/reviews`, `mcp_checks.json` and `pages.json`. Failed shared checks remain open after an individual board succeeds.
* Only a verified live integration counts towards a sync milestone. Records in review, partial, hold or locally verified state do not count. Keep the default process free of rendering and publishing actions. The explicit sync request for this run uses the repository's staged PowerShell command in a visible window at each 250-board milestone. Defer when another sync is active.

## Recovery

Create `expansion/stop_after_board` in the isolated copy to request a checkpoint. Wait for supervisor exit before maintaining shared code and remove this specific stop request before resuming. Check for changes to manually authored files. Reruns compare saved hashes for all normalized output, definitions and both READMEs. For a drift error identify the changed path and its owner before attempting a rebuild. Preserve all original CAD and earlier verification receipts. Never mark a board complete from its source receipt or from the presence of a PCB alone.

Use the project Python environment to run `-m unittest boards.ingestion.expansion.test_guardrails` and `-m boards.ingestion.expansion.test_sync`. Run `-m boards.ingestion.expansion.pages --verify` from the isolated workspace after the index and page jobs have completed.

## Recovering earlier catalogue entries

* GitHub project discovery uses a filtered, depth-one fetch of a pinned revision. The temporary bare repository must contain one commit and trees only. The manifest retains its root tree hash. Download the required sheets, CAD, local libraries and notices separately. Check the Git blob and SHA-256 before recording each file. Treat executable-mode CAD as data. Never follow symlinks or submodules.
* Preserve source receipts and prior decisions. Reassess scope-only holds using the public hardware intake procedure below.
* For a library beside the PCB directory, resolve each table path against the pinned tree. Preserve the upstream files and table verbatim in the source manifest. Only the converted copy gets a new project-relative URI. Review paths that leave the repository, missing files and basename collisions.
* A connector return can be named after a different pad in the schematic. Compare every reference, unit and pin on the two nets. Accept auto-generated aliases for diagram edges only on exact membership. Record both names. Never silently exchange D+ and D− or assume a pad called GND has a net assignment.
* If an exporter stalls while loading the board, check the board log for font substitution. The interactive BOM subprocess directs wx diagnostics to stderr. Inspect any logos rendered with substituted fonts. Shared legacy timestamps may identify multiple holes only when unnumbered, unconnected NPTH features have distinct coordinates. Do not apply this exception to electrical pins.
* After changes to matching rules, run a controlled refresh on affected ranks with the same KiCad environment as the supervisor. The refresh requires a saved proof. Preserve the prior proof, receipts, authored YAML and review decisions. Store superseded generated files under the board's ignored linked_history folder only if every prior digest matches. Test a second pass and compare both terminal count and the assigned pattern. In the staged workspace refresh_and_resume.ps1 runs this operation on the first six affected ranks and resumes from batch four.
* For the focused tests include boards.ingestion.expansion.test_local and boards.ingestion.expansion.test_matching with the guardrails suite. For a sheet export change compare the output of board, board_pins, board_bottom, board_pins_bottom and board_mechanical at full size. Verify actual RGBA values rather than PNG file size. Also compare the per-reference schematic previews across hierarchical designs.

## Early import recovery

Use `python -B -m boards.ingestion.expansion.legacy_review` from the isolated workspace after acquisition exits. Review the eligible count before adding `--apply`. This reopens only old missing-pair holds with an exact KiCad PCB, .pro and .sch stem at the pinned revision. Scope holds, conflicting identities and other file names remain untouched. A legacy sheet must still satisfy the version, symbol cache and connectivity checks. Retain the recovery receipts.

Use `python -B -m boards.ingestion.expansion.readmes` between batches to update previously verified module sections. The earlier text and verification receipts are preserved under `expansion/amendments`. If interrupted, replay the same command. The next shared pages check follows the local pattern, function, module SVG, source, notice and model links. Compare the stored digest and investigate manual changes before proceeding.

For repeated keys, LEDs and protection devices check the exact ordering code, manufacturer if supplied, both schematic and copper pins and package orientation. Bottom-side Y coordinates reverse in the source pad frame. A value match alone is insufficient. Preserve copper and keep unresolved cross-checks as candidates. Never substitute a similar diode topology. Compare several drill-heavy outlines pixel for pixel at 72, 144 and 300 dpi after changing sheet generation.

Before live integration run `python -B -m boards.ingestion.expansion.handoff` in staging. Compare the approved source file list against live checksums. The code-only option `--apply-code` is for the lead after other builds and syncs exit. The journal preserves previous bytes and allows replay only on exact known digests. It does not publish boards, assign IDs or sync. Check the isolated fixture tests in test_handoff and all current guardrails first.

## Evidence for expansion boards

* Preserve the exact upstream symbols. A 404 for the legacy cache is a missing dependency when the PCB, sheet and project were already retrieved. Do not replace it with a current system symbol. Mirrored legacy symbols must pass the exported pin group comparison after translation, including the 90 and 270 degree cases.
* Include connector positions with no named copper. For example, J3 on the LG HVAC adapter has twelve explicitly unused contacts. A symbol for a missing test point still needs a role and an unresolved pad warning. Preserve conflicting signal labels even if a header appears to be reversed.
* For an old KiCad anonymous pad name, check the schematic no-connect flag, actual reference and pin, one feature in MCP, and one pad with no segments, arcs, vias or zones in the normalized PCB. Keep both names in the analysis evidence. Never suppress a routed or shared net. Eagle N$ names and escaped slash labels can become diagram aliases only when the complete endpoint sets agree.
* Review project licence scope separately from source ingestion. For Freetronics preserve the actual licence, contribution and change notices when present. Do not mistake EAGLE editor terms for board terms. For Watterott check the explicit project grant and its link in the pinned README. Run the reassess module without flags for the list of previously inconclusive project statements. The --apply option only permits local processing and repeats the duplicate and restriction gates.
* The sibling inventory is sealed after the primary, alternative and hold batches. Use all_rows() for handoff and restart. Never run index_live() to replace the original baseline after registration.

## Refresh and integration

In the isolated tree run the references module when an earlier project's presentation signature changes. It builds the affected outputs in a disposable mirror, checks a second unchanged pass, records a replayable journal, and verifies PDFs and file hashes. After a refresh recheck the proof against the transfer decision. Every change of evidence needs an updated decision.

Run the live_validation checks only after the installed group has passed a local no-render build and catalogue refresh. The accept module takes the pinned decision file from the lead in staging and verifies the handoff journal, raw Markdown links, pattern and function examples, model issues, layers, schematic evidence, terminal queries, current source and matching identities. It checks the complete group before writing completion events. A staged proof alone never counts toward the 250-board sync milestone.

In the main checkout use `action_render_queued.bat --expansion-only --list` to inspect the expansion queue. The same command without `--list` is for the later rendering phase only. It excludes the initial catalogue. A queued board may still lack models for unidentified components.

## Evidence checks during a long run

For a failed diagram, compare every switch, test symbol and mounting position with the exported schematic. Preserve repeated references as issues. Count a footprint demonstration separately from a circuit only when its README says so and the board has one isolated footprint, no edge drawing and no routing. Keep mechanical plates with a review note if symbol pins and physical lands differ.

A legacy bus entry must have one bus endpoint and one wire endpoint. Check both diagonal directions, then compare the entire translated netlist with PCB pad groups. When an oval drill has one dimension, compare both axes against KiCad before accepting the equal-axis interpretation.

PDF hierarchy links follow the canonical family. A historical split USB hub path has a single usb_hub level. Verify the URI of every embedded link, including repeated links to one family. A failed build must leave no new pattern assignment.

After the initial handoff the live source directory and its isolated counterpart must agree. Registration journals reference exact staged hashes for new files, and keep before and after images for changes to existing registries. Do not change sealed inputs while a registration is pending. If a transfer stops, inspect the stored request, changes and destination hashes before replay. An edited destination invalidates replay.

## Handling evidence conflicts

A project name or symbol library prefix alone cannot identify a board pattern. Check the component name after the library separator and an actual net, value or package. Compare the exported KiCad net names with the original Eagle names, especially anonymous N$ signals and references with no numeric suffix. An empty Edge.Cuts layer declaration does not define an outline. Confirm both board and footprint drawings before reporting a BOM failure.

Use `python -m boards.ingestion.expansion.reassess --case` inside the isolated work tree to preview rejected tree aliases, then add `--apply` to retry. GitHub owner casing may vary only with the same pinned commit and blob at the exact case-sensitive CAD path. Keep the original receipt. Every recovered revision must pass the same identity and hardware-licence checks as other candidates.

Check diode suffixes against the actual body. A 1N4148WS value must never select 1N4148W by substring. Preserve a separate review for SOD-323F when the only exact alias is SOD-323. Retain the old proof and check the linked board and terminal membership again after a rematch.

## Repeated circuits and isolated pins

Use the existing `connector/arduino_shield` family. Splitting `arduino/shield` gives the same public ID with a different parent. Check new paths against all canonical prefixes. For provisional passive banks, require the same sheet, explicit schematic endpoints and corresponding copper endpoints. Keep prior nested roles and unit assignments. A capacitor bank alone is not a regulator.

Trace addressable LED chains from DI to DO. Verify the start and end pad on each chain and use measured positions to group rail pads. In the seven-ring WS2812B design, the 40-pixel ring uses PAD25 and PAD28 for data, but PAD22 and PAD23 for power. The 60-pixel ring uses PAD21 and PAD24 for data, with PAD26 and PAD27 for power.

An Eagle anonymous net with one pin can appear as an unconnected terminal in KiCad. Require the original schematic pin, exact device gate and pad, original PCB contact, converted PCB, exported pin and MCP features to agree. A second terminal, trace, arc, via, label or zone precludes automatic resolution. Preserve the anonymous net and KiCad name together in the analysis.
For an imported open pin on a routed signal, compare the two original sources before editing the conversion. KitTen duplicates the D13_SCK label on import. The reviewed converter correction pins both source hashes, checks the wire endpoints, moves one duplicate and requires that the entire exported netlist change only by restoring IC1.19. A different layout or net requires fresh review.

## Batch review and source reuse

When a live group has been installed, refresh the live MCP catalogue before checking staged navigation. A partial index must stop the shared checks. Repeat the affected batch and require successful search, page generation and the unchanged page test.

Compare the text of the design README and the licence file, including any scoped hardware section. Freetronics POEXTRACT names TAPR in its README but includes a Creative Commons file. Keep it isolated even if the electrical checks pass. Verify explicit Watterott notices against each pinned file. Record the selected CAD revision because the upstream photo can depict a different version.

For additional designs, reuse only responses with the same pinned URL and Git blob. Check size limits and the blob even on cache hits. Hardware licence files may be separate from the ancestor notices. Preserve their ordering for a reproducible source manifest.

## Eagle connectivity checks

If all nets disappear while the diagram still looks connected, count actual KiCad wires versus polylines. The ACS72X v10 import turned 19 wires into artwork because its Eagle file omitted the layer 91 declaration. A pinned correction adds only that declaration to a temporary input and requires the original wire count and all six PCB terminal groups in a fresh schematic export.

Watterott PASSER marks have one unconnected circular 0.7 mm land (0.762 mm on some PASSER footprints), no paste and no symbol pins. Check both the footprint and geometry before removing them from the physical BOM. Preserve real contacts and wired pads. Use KiCad's exported references for connectors or component variants that end in letters.

For an adapter with many interfaces, identify the function before selecting a generic bus family. Check the actual chip and signal evidence. An I3C sensor card has sensors, while an I3C driver may have only buffers and pull-ups.

For digit-leading Eagle references compare KiCad UNK names explicitly. Require one unambiguous alias and identical pad numbers and named nets. Do not guess that UNK10 is pin 1. PASSER marks can appear on either side, and must have no net, paste or drill.

For model preparation, a lone pin does not establish rotation. Only the exact 2.54 mm vertical single-pin header can use the centred drill and four measured, closed body faces to constrain placement. Leave oversized holes and absent outlines unresolved. For the Watterott LED on C0603, the Eagle C pad is the cathode and maps to OOMP pad 1. Verify the A and C locations and the LED identity. Do not apply that mapping to polarised capacitors.

On Watterott display boards, LED+ and LED- can be the names of solder jumpers. Require the exact symbol, body name, number of lands and pad dimensions and positions before excluding them. Their terminals still belong to the backlight block.

Review the actual PDF preview. Unsupported subscript digits can look like question marks, even when the SVG and source notes are correct. For the standard PDF font, check that CO2 and CH4 remain legible.

## Complete schematic projects

Read both schematic/top_level_sheets in the KiCad project and the child sheet nodes in each schematic. The Eagle importer can create parallel roots. The HDMI board uses two roots and the CO2 board three. A successful comparison of two workbook exports alone can miss an omitted parallel sheet. Compare the actual converted directory against the linked project and export both netlists from independent temporary copies. Verify all sheet paths, symbol identities and pin groups. A native root filename may be changed to working.kicad_sch only when the source manifest proves the old name. Keep original files byte-identical.

The Raspberry Pi display repeats some contactref entries on one signal. Group identical contacts by pad and net. Different nets on the same pad still require investigation.

## Package evidence and placement

Measure the actual copper before trusting a name. The VPP Maker schematic says BAT54W, while D2 uses a three-pad SOT-23 on the PCB. A SOD-323 match would assign the wrong package. The LS-GTB LED values say 0402 and the footprint says 0603. Leave these identities open. A polarized EIA-3216 part marked TANT needs a verified voltage and polarity. A generic 1206 capacitor is insufficient.

For a solder jumper, compare the Eagle device, value, package, exact land sizes and positions. On the Raspberry Pi DPI HAT, LED+ and LED- select backlight connections. All five jumpers are on the underside. Reverse local Y only when all pads are on back copper. Preserve the contacts in the electrical circuit and omit them from purchased components. A real CHIPLED_0805 on the RedFly shield instead has A and C lands 2.1 mm apart. Confirm the library's cathode is pad 1 before registering the model.

Run each independent KiCad export with the same toolchain as its input format. Set KICAD_IMPORT_CLI for Eagle and KICAD_STABLE_CLI for native boards when running the live validation command in a mixed environment. A failed export must stop acceptance for that board. Recheck the reported sheet set, component count and net count against the source before retrying.

## Hardware scope procedure

Start a record for each repository, pinned commit and design path. Keep the exact upstream spelling. Work from the staged source manifest and compare original bytes and Git blobs before relying on a notice. Never execute upstream files.

1. Check the design's directory and each ancestor. Include README variants, COPYING, NOTICE, LICENSES, hardware-specific files, contribution or change lists, and linked documentation at that revision. Compare the file tree to the saved source manifest. Older filtered trees can omit relevant files. Use a blob-free metadata fetch and selectively retrieve missing text only.
2. Read the design title block, author and comments, silkscreen, schematic notes and board descriptions. Look for SPDX identifiers, explicit licence versions, copyright credits, OSHWA identifiers and location of source files. A footprint's own licence, an OSHW logo or a quoted external example does not settle the board's terms. Inspect a matching project-specific upstream release when the repository points to it. Record a different revision as separate evidence.
3. Identify what each statement covers. Record hardware, schematic, PCB, documentation, firmware and tool terms separately. A software-only GPL statement or the terms of an Eagle installer are insufficient evidence for a hardware grant. Record conflicting or absent terms for release review and continue local CAD intake. Do not infer the licence of another project from its owner.
4. Record the path, line or title field, immutable source link, short supporting excerpt and file SHA-256. Include the design path, copyright holders, licence name and version, attribution, change notices, share-alike or source obligations, exclusions and conflicts. Preserve the actual documents. Flag conditions that require external contact to the lead. Do not send a message or attach an invented licence.
5. Reuse an evidence record only when the revision, exact hashes and covered subtree agree. Recheck design-specific exceptions in each board. The lead verifies identity and duplicates again before enabling local analysis. Publication has its own attribution and source review.

Run `python -B -m boards.ingestion.expansion.scope_scan` from the isolated workspace for local evidence. `expansion/scope_review/leads.json` contains search leads, including negative results. The deeper tree pass in `scope_tree` checks missed notice names and selected original CAD. Neither command approves a licence. Keep the original decision and the new evidence when reclassifying a hold.

When a legacy download reports 404, capture the exact path. If the missing file is the symbol cache, check the same pinned revision for legacy libraries, rescue files and renamed caches. Require the exact devices, unit and pin definitions, net groups and any dependent sheets before converting. A similar model number in today's KiCad installation cannot establish the historical wiring.

## Missing legacy KiCad symbol caches

A project cache holds the symbols the author actually used. An installed edition of KiCad can supply comparison material. KiCad explains [how legacy sheets resolve symbols](https://docs.kicad.org/8.0/en/eeschema/eeschema.html#opening_legacy_schematics).

1. Check the exact pinned tree, the project folder, sibling library directories, rescue libraries and ignore rules. Distinguish absent files from binary files, malformed XML and licence scope holds.
2. Use `cache_history` to query the exact repository path at the pinned revision. Inspect the parent of a deletion. A zero count rules out only that path in this history. Note any truncated lookup. Search renamed paths separately.
3. Run `cache_check` in the isolated workspace for a byte-identical sheet. Require identical original PCB, schematic and project bytes and save the cache URL, commit and SHA-256 separately. The main project pin stays unchanged. The lead may use `recover_inputs` for explicitly reviewed ranks after checking identity and scope. Revalidate every normal CAD and documentation gate.
4. If a sheet changed, compare the changes, including single wire deletions. Use prior caches or pinned stock libraries only as diagnostic inputs. Check library identity, units, aliases, pin numbers and positions, isolated pins and the complete PCB net partition. Do not put a trial cache into originals. A connected-net pass alone cannot verify a footprint or an entire design.
5. For reference differences, compare each original symbol timestamp with the footprint path, footprint family, value and actual pad groups. Test only unambiguous one-to-one aliases in temporary files. Preserve both names and document the finding. An alias trial cannot clear a production mismatch.

For Eagle, check multiline credits and adjacent text rows in board and sheet plain sections. Preserve alternate notice names such as `README.markdown`, `_rewrite_README.md` and the hardware licence subdirectory. Treat contradictory terms or an absent version as open release questions. Keep board-specific credits distinct from library and installer terms.

## Public hardware intake

A publicly reachable schematic and board at the recorded GitHub revision qualify for local intake. Verify repository, revision, path, Git blob and SHA-256. Keep each available upstream notice and record specific hardware restrictions or conflicting claims separately. An absent notice, software-only terms or an uncertain hardware licence no longer blocks analysis. Public access alone does not identify an open-source licence or confer redistribution rights. Do not assign software terms to the board or publish a claim that the designer granted permission.

Run `python -B -m boards.ingestion.expansion.public_intake` from the isolated workspace to retry scope-only holds in rank order. The command saves prior decisions in `expansion/recovery`, checks for duplicates and stops each failing board at its actual technical blocker. Reopened entries are pending work. A local build and the shared catalogue checks must still pass. Keep the original queue unchanged.

Carry the standard legacy fill warning and cache-based sheet translation note in the analysis and board README. Require the verified conversion evidence, hashes and pin comparison. A geometry change, invalid pad, unmatched terminal group, unknown diagnostic or missing file still needs repair. No manufacturing or hardware validation is implied.

## Technical hold recovery

Use the isolated workspace for these commands. Run `python -m boards.ingestion.expansion.tech_scan` and then `python -m boards.ingestion.expansion.technical_retry`. Check `expansion/reports/hold_recovery.md` after each batch. Keep the original queue and historical reasons. A reopened receipt still requires all CAD, pattern, module, documentation and integration checks.

* For zero-byte files, allow only verified empty README.md, README.rst or optional KiCad design rules. Preserve the bytes and both hashes. Never extend this to a schematic, layout, project or cache.
* For obsolete or external library paths, never follow the workstation path. Confirm native embedded symbols on every sheet and placed footprint geometry. Retain the exact library tables under `original/dependency_evidence` as inert text. Use the embedded definitions to build the local OOMP libraries. Record missing instances, a missing root sheet or old modules for investigation.
* For Eeschema version 5, require one sheet, an exact cache, a verified PCB conversion and matching connected pin groups. Keep missing and ambiguous symbols blocked. Retain conversion warnings and any zone-fill caveat.
* A legacy one-pad net may be physically isolated without an explicit no-connect marker. Require one generated unconnected schematic terminal, the same sole pad in the source, converted PCB and routing export, and no assigned track, arc, via or zone. Record the evidence without inferring design intent. A routed pad, missing pad or split net still needs review.
* Verify the primary pattern with an independent CAD signal, such as a specific IC, footprint or named net. Use a narrow project rule for ambiguous titles. Recheck the actual partition and generated diagram.
