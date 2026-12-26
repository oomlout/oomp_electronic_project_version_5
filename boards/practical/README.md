# Extend KiCad with OOMP

Run [action_extend_kicad_with_oomp.bat](../../action_extend_kicad_with_oomp.bat) on the prepared project computer once E: is connected. The launcher's check argument runs a local sampling check against the cached catalog. It does not launch KiCad or require E:. The full build uses the component split manifest from the completed joint release.

The parent release contains **458,474 conversations and 57,794 preference pairs**. The builder accepts the verified original at E:\kicad_with_oomp\release-20261223-224734-486243 or its preserved location at E:\retired-oomp-20261223. It refuses an incomplete, sample or already extended source. Keep the source and the installed OOMP library available. The original KiCad foundation is already included once.

## Run and resume

Keep both catalog services available. The launcher prints a heartbeat every 30 seconds. Create E:\kicad_with_oomp\PAUSE to stop after the current exercise. Remove that file and rerun to resume. Packaging resumes by checksum if interrupted. The launcher never trains, registers or uploads a model. Allow space for a full copy of the joint release and the new evidence.

- The result is E:\kicad_with_oomp\release-joint-v3. Its COMPLETE.json includes the final counts, extension shortfalls and checksums. Review shortfalls before training. A folder beginning with building- is still in progress.
- Use the **sft** directory and default **all** config as the full supervised target. All 15 existing subsets, board images and tool transcripts are retained. The practical subset is included exactly once. Loading practical separately is useful for focused practice. Appending that view to all would duplicate those rows.
- The **preferences** directory retains the previous placement and routing pairs, unchanged, for the ranking step. Never count those pairs as additional supervised conversations.
- Keep private and review outside the public dataset. They contain evidence, rejected attempts, scores and the replay archive. Keep test sealed. Review source rights and redactions before publication.
- Local checkpoints and temporary staging live under data_not_in_git\joint-v3. Keep this directory if E: disconnects. Each successful attempt has a receipt. Resume checks parent, generator and processor fingerprints. Private KiCad sessions use local scratch under data_not_in_git\practice.

## How to use the extension

For a model starting from scratch, retain the foundation, teach practical work before advanced layout, then use the placement and routing preferences separately. For an existing joint checkpoint, focus follow-up training on practical examples with some replay from component lookup, project research and KiPilot basics. Measure gains on validation before increasing the weight of the new subset. Only the new examples have been checked against the 4,096-token cap.

The practical subset is a pilot inside the joint dataset. The original brief, sampling guide and 3,208-ID inventory are preserved under kit. The target is 1,000 train exercises and 100 each for validation and test. A fragment is only one part of an exercise.

- Train uses 300 blank projects, 250 existing projects including 50 completed requests and 100 lost replies, 350 faulty projects and 100 blocked requests. Of these, 240 are scheduled for PCB transfer to allow for exclusions.
- A single primary counts towards the category quota. Sample by category, machine geometry and part. Assign each machine geometry to one split and restrict every primary and fallback to its inherited catalog split. The common 10 kΩ fixture resistor is reused across splits and reported separately. Within the practical subset, primary IDs, machine layout pairs and geometry families are disjoint. Earlier reference projects may contain the same components. Close equivalents with different machine geometries may still exist.
- The tasks test **unpowered contact verification**. They use different probe topologies, actual pin roles, rotation, repeated pad counts, hand and machine variants, schematic crops and explicit isolation of unused pins. They do not qualify a component for live operation. Blocked requests require missing customer evidence. The lost-reply pair creates the two possible saved states without causing network faults.
- Real scoped handlers retrieve installed names and catalog matches. The project MCP contributes only aggregate usage. No benchmark briefs, agent traces or designs are inputs. A local KiCad process and a private KiPilot endpoint handle each exercise. Deliberate faults are seeded before capture. The live item IDs are kept in the review transcript. The assistant sees filtered observations and only makes claims those observations support.
- Exported KiCad XML must match all intended pin groups. The grader also checks no-connect markers, pre-existing reference identities, geometry, values, preserved wiring and labels. Transfers require a fresh board, exact placement count, successful reopen, footprint identity, physical pad multiplicities and matching net names. ERC and DRC findings are retained. An unrouted PCB may have violations. No example certifies fabrication readiness.
- Unsupported bodies, explicit NC targets, ambiguous mappings, missing assets and examples above 4,096 tokens are excluded. Up to three alternate candidates from the same category and split may fill a rejected slot. Unfilled slots and failed attempts are reported. Unsupported multi-unit or mirrored cases, active circuit behavior and routed-board preservation require a later expansion. Never score these as covered.

## Reproduce and audit

Run the following from the repository root in the prepared Windows checkout.

    data_not_in_git\dataset-env\Scripts\python.exe -B -m boards.practical.check_joint
    data_not_in_git\dataset-env\Scripts\python.exe -B -m boards.practical.working --smoke
    data_not_in_git\dataset-env\Scripts\python.exe -B -m boards.practical.working --replay <folder-containing-receipt.json>

Smoke mode writes a new local three-exercise package only. Replay checks fixture hashes and reruns the saved-file grader on a disposable copy. The calls in calls.json are review evidence. Replay does not execute arbitrary recorded tool calls. For independent agent evaluation, provide only the before files and the first task, then compare with the private rubric. Use the same permissions and tool versions for Codex, Claude Code and the unchanged base. Score diagnosis, action, exact connectivity, preservation, transfer and honest blocking separately on validation. Use test only after selection. These comparisons are separate from generation.

The prepared machine uses KiCad 10.99, KiPilot 0.4.0 under data_not_in_git\kipilot-mcp\win64, kicad-tools 0.30.0 and dependencies in data_not_in_git\practical-kct, and the monitor's windows_mcp.py, kipilot_session.py, kipilot_guide.md and oomp_guide.md under data_not_in_git\practical-adapter\benchmark_tools. The hashes in lab.py pin this snapshot. The dataset-env environment supplies the repository's packaging dependencies. The kicad-trainer-test environment runs the local kicad-processor with the real boards.training.data.encode routine and no model weights. No hosted model or inference service is needed. The launcher depends on this checkout and its local environments.
