# Practical KiCad with OOMP
## Brief for the training set designer

**Goal** — Give the agent an unfamiliar, partly built circuit. It should inspect the existing work, select appropriate components, make a change, verify actual connectivity, and recover when an operation fails. A successful tool response alone cannot establish success.

Keep the current foundation. Add a separately versioned practical stage before advanced layout. The existing foundation contains 9,006 non-preview placement calls, all resistors or capacitors. Of 9,004 supervised netlist requests in the expanded training split, 9,003 show just three net names and one has no response. The missing lesson is how to decide what to do next when the saved design disagrees with the request.

### Start with a pilot

Proposed targets for review, not observed results. Build **1,000 independent training exercises** and reserve **100 validation and 100 test exercises** from separate design families. An exercise is one starting state and engineering goal. Three conversation fragments from the same exercise count as one exercise.

| Starting condition | Training exercises | Expected behaviour |
|---|---:|---|
| Blank project | 300 | Choose parts from requirements, create a valid sheet, connect and save. |
| Existing work | 250 | Inspect, make one requested change and preserve unrelated work. Include already-completed requests. |
| Deliberately faulty design | 350 | Locate the fault, apply the smallest supported correction and verify again. |
| Ambiguous or blocked | 100 | Identify missing evidence, inspect alternatives or explain why a safe correction is unavailable. |

Include at least 200 exercises that go through footprint assignment, PCB transfer and reopening the resulting board. Include at least 100 that resume after a lost tool reply or context reset. These overlap the table. For at least half of build and edit exercises, give functional requirements without furnishing the final coordinates, library IDs or call sequence. Start with short tasks and then remove the hints.

### Make component diversity measurable

Choose the **primary component** whose behaviour the exercise teaches. Count each exercise once in this table. A sensor circuit with six bypass capacitors still counts as a sensor exercise. Track every supporting part separately.

| Primary component | Target per 1,000 | What should vary |
|---|---:|---|
| Resistors and capacitors | 150 | Polarized and nonpolar, arrays, values, ratings and pin offsets |
| LEDs and other optical parts | 150 | Anode and cathode, common pins, multichannel parts, indication and sensing |
| Connectors | 150 | Pitch, row count, orientation, pin 1, keyed variants, shields and retention pads |
| Switches, potentiometers and relays | 100 | Contact states, duplicate pads, wiper and coil connections |
| Diodes and transistors | 150 | Polarity, BJT and MOSFET pin order, alternate pinouts in the same package |
| Power ICs | 100 | Input, output, ground, enable, decoupling, thermal pads |
| Logic, analog ICs and sensors | 150 | Power pins, unused inputs, multi-unit parts, buses and address pins |
| Other supporting parts | 50 | Crystals, inductors, ferrites and fuses |

Aim for at least **250 distinct verified part IDs and 120 distinct symbol/footprint layout pairs** in training. Report actual coverage and shortfalls. Spread practice across surface-mount and through-hole parts, different pin counts, fine and coarse pitch, orientations, and both solder variants where available. Use existing rotated and mirrored fixtures if the tool cannot generate them. Vary circuit topology and intended function as well as geometry.

Use the [OOMP sampling table](oomp-sampling.csv) and [column guide](SAMPLING.md). Sample a category first, then a layout, then a suitable part within that layout. Exhaust distinct suitable layouts before repeating popular ones within a category. Include paired contrasts such as same package with different pin functions, or same function with a different package. Colour and value changes can teach specification selection, but cannot establish new layout coverage. Verify a stock KiCad substitute if OOMP has a gap and record the source. Never invent a mapping to fill a quota.

### What every practical example should teach

1. **Inspect before changing anything.** List files and the active document. Inspect existing references, units, item IDs, values and coordinates. After a timeout, check whether the previous edit persisted before retrying. Distinguish legitimate multi-unit symbols from accidental duplicate components.
2. **Choose and check a part.** Record exact OOMP ID, relevant specifications, package, symbol ID, footprint ID and solder variant. Verify polarity, pin functions and pad numbers. Explicitly account for shields, thermal pads, mounting tabs and repeated pads. Retain unknown values as unknown.
3. **Wire to real pin endpoints.** Read symbol-local pins, unit, orientation and mirror state. Transform them into sheet coordinates using the actual KiCad convention. Avoid a universal pin offset. Verify the expected connections by reference and pin number, including intended no-connects. Catch unintended shorts as well as opens.
4. **Transfer and inspect.** Save and close the schematic before file-based footprint edits. Assign footprints to unambiguous physical references. Check the saved schematic, then convert once to a fresh board. Preserve existing routed work. Compare placed, failed and expected components. Reopen the PCB and compare references, footprints, numbered pads and nets with the intended circuit.
5. **Prove the result.** Run current ERC and DRC where applicable. Distinguish errors, warnings, missing documents and checks that could not run. Inspect the exact saved result after reopening. Report unresolved issues and never claim fabrication readiness from a successful save.

### Illustrative exercises for the pilot

| Give the agent | Accept only when |
|---|---|
| A connector placement timed out, but the part is already on the sheet. In a paired exercise the call genuinely failed. | It inspects the sheet first. The final design contains exactly one intended connector in both cases. |
| Two unrelated single-unit parts share a reference. In a contrast case two units legitimately share a package. | It identifies the correct case by unit and identity, avoids ambiguous footprint assignment and preserves valid units. If the tool cannot repair the collision, it reports precisely what is blocked. |
| Two nets have plausible labels. One wire ends one grid step short of its pin. | It locates the absent pin membership, corrects the endpoint and proves that the intended pins share the net without joining another net. |
| Two packages have equal pin counts but different functional mappings. | It checks the actual pin-to-pad mapping and rejects the incompatible choice. |
| A conversion reports success but omits a component. | It notices the missing reference, identifies the cause, protects existing work and confirms the corrected saved PCB. |

**Coordinate illustration for the designer.** In the installed `OOMP:electronic_led_0805` symbol, pin 1 is K at local (−3.81, 0) mm and pin 2 is A at (+3.81, 0) mm. With an unrotated, unmirrored origin at (50.80, 38.10) mm, the endpoints are (46.99, 38.10) and (54.61, 38.10). The installed `OOMP:electronic_resistor_0603_10000_ohm` instead has local pin offsets (0, +2.54) and (0, −2.54) mm. Make the agent retrieve these differences. In the rotated exercise generate expected endpoints from KiCad independently. These coordinates illustrate a test, not a measured circuit result.

### Match the execution environment

- Capture real tool calls and responses in disposable KiCad 10.99 projects using KiPilot MCP 0.4.0 and the same scoped `kct` adapter as the target harness. Pin versions and record schema hashes. Test the mappings with both Codex and Claude Code. One document may be active at a time. Use relative workspace paths and actual JSON argument objects.
- Include `kct/oomp_parts`, `kipilot_lookup`, `assign_footprint`, `create_pcb_from_schematic` and `check_board`. Teach the distinction between an installed name, a catalog match, a preview and a committed edit. Limit project lookup to aggregate part usage in benchmark-compatible examples.
- Capture the actual netlist response, including item IDs where provided. Never fabricate pin membership in the tool output. If the agent lacks sufficient evidence, teach an available inspection step or an explicit limitation. The offline grader should independently compare saved connectivity against the expected groups of (reference, pin) pairs.
- Keep the existing Parquet conversation schema, tool menus and call IDs. Store expected results, source hashes, before/after files, tool versions, check reports and failure labels outside the model-visible prompt. Supervise verified assistant actions and replies. Place a deliberately bad edit in the starting fixture or rejected example, not in the desired assistant actions.
- Count tokens with the actual Qwen processor, tool menus and images. Keep every intended supervised row within the current 4,096-token limit. Split long workflows at verified checkpoints and provide the state needed to resume. Preserve the exercise ID and split. Report exclusions by task and component family.

### Release criteria

Deliver a coverage table by component category, layout pair, pin count, fault, action and split. Separate successful commits from previews. Provide at least one independently replayable example per failure family, plus a list of rejected or unresolved records. Check that seed data, logs and saved files are sanitized before distribution.

Keep related circuits, parameter changes, repairs and before/after pairs in one split. Include unseen part layouts and independent circuit families in held-out evaluation. Exclude benchmark briefs, traces, outputs and solutions. Validate every positive result by reopening its saved files. Separately score correct diagnosis, correct action, exact connectivity, preserved unrelated state, PCB transfer and honest reporting of blocked work.

Before scaling up, compare against the unchanged base model on the validation exercises using the same harness and tool permissions. Report failures by family. Reserve the test set for the final evaluation.
