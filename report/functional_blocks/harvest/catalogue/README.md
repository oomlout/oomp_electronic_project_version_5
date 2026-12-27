# From ten reviewed examples to the full OOMP catalogue

**Recommended start** · [Copy the goal](start_goal.txt) · [Open the assignment list](queue.csv) · [Check the frozen inventory](snapshot.yaml) · [Review Wave A](../wave_a/README.md)

The December 26 snapshot contains 1,883 projects. Retain ten existing partitions as regression fixtures. Process each of the other 1,873 full IDs once as a primary assignment. Keep secondary tags for other functions. A sensor on an MCU board can contribute to the sensor library even when the project is scheduled with controllers. These are scheduling hints, not accepted classifications.

## After each wave

Use the [backslash prompt](start_goal_backslash.txt) or [slash prompt](start_goal.txt). Each launches the same assignment when submitted as a goal. Save a short review in `reviews/<wave>.md` beside this plan. The review is an automatic checkpoint.

1. Compare predicted and actual coverage, error patterns, reuse, worker time, review effort and storage. Recheck whether the previous improvements worked.
2. Cite a successful board and a difficult case. Record recurring failures and affected families. Choose up to three changes with a measurable expected benefit.
3. Test changes against representative examples and old regressions. Document what changed, what passed, what was rolled back and which repairs to retry. Update the guide and tests.
4. Set the next batch, risk checks, worker allocation and revised forecast. Continue automatically. At M save the closing assessment and unresolved evidence list.

## Schedule

Run **R alongside B**. Start its diagnostic pass immediately, proceed with healthy boards and revisit its unresolved cases after each relevant fix. The remaining rows proceed in order. A batch is a saved checkpoint, not a request for user approval.

| Wave | First assignment | Boards | Batch size | Batches | Focus |
|---|---|---:|---:|---:|---|
| B | Mixed calibration | 20 | 5 | 4 | Prove variable block counts, native KiCad, cross-vendor reuse and restart. |
| C | Likely I²C sensor boards | 222 | 20 | 12 | Trace SDA and SCL, ports, pull-ups, address options and voltage domains. |
| D | Small breakouts, inputs and adapters | 225 | 30 | 8 | Separate passive pin mappings, switches, protection and genuine mechanical objects. |
| E | Interfaces, radio, storage and clocks | 170 | 20 | 9 | Distinguish data paths, transceivers, termination, oscillators and support circuits. |
| F | Power, battery and converters | 80 | 15 | 6 | Trace each rail, feedback and protection path. Record unknown ratings. |
| G | MCU and controller candidates | 212 | 15 | 15 | Classify the board by purpose. Separate reset, boot, debug, clock, USB and I/O. |
| H | Other sensor candidates | 67 | 15 | 5 | Inspect analog paths, SPI, combined sensors and unsupported interfaces. |
| I | Display, lighting, audio and drives | 178 | 15 | 12 | Trace controls, outputs, drivers and their supply domains. |
| J | Shields, mixed and unclassified boards | 319 | 12 | 27 | Verify host interfaces. Discover missing patterns instead of forcing a category. |
| K | Dense and specialist single-sheet designs | 223 | 5 | 45 | Compare subsystems and shared resources before nesting them into the full board. |
| L | Multi-sheet designs | 104 | 4 | 26 | Validate sheet instances, hierarchical ports, globals and repeated references. |
| R | Repair and partial evidence | 53 | 5 | 11 | Start with B. Reconstruct missing exports from verified sources where possible. |

**M · Final reconciliation** has no new assignments. Reconcile all 1,883 IDs, including the original ten and the repair queue. Verify that each original project still resolves, all changed inputs were revisited and every accepted record links to its evidence. Report complete, justified non-electrical, partial and blocked counts separately. A project with a broken cache or missing schematic does not pass just because the queue has emptied.

## Wave B is the scaling test

| Group | Test | Five assignments |
|---|---|---|
| B01 | Paired environmental and thermal sensors | [abac98](../../../../parts/oomp_project_github_adafruit_adafruit_bmp280_breakout_pcb_adafruit_bmp280_current/README.md), [18cbbd](../../../../parts/oomp_project_github_adafruit_adafruit_bmp280_breakout_pcb_adafruit_bmp280_stemma_qt_current/README.md), [a733a2](../../../../parts/oomp_project_github_sparkfun_qwiic_bme280_ccs811_combo_css811_bme280_breakout_current/README.md), [1c73f5](../../../../parts/oomp_project_github_adafruit_adafruit_mlx90640_pcb_adafruit_mlx90640_ir_thermal_camera_current/README.md), [4c5606](../../../../parts/oomp_project_github_sparkfun_qwiic_ir_array_mlx90640_sparkfun_mlx90640_qwiic_breakout_current/README.md) |
| B02 | Motion, optical and analog controls | [12d373](../../../../parts/oomp_project_github_adafruit_adafruit_lsm6_ds33_lis3_mdl_pcb_adafruit_lis3_mdl_lsm6_ds33_current/README.md), [43ba0d](../../../../parts/oomp_project_github_adafruit_adafruit_analog_accelerometers_pcbs_adafruit_adxl326_current/README.md), [8309b6](../../../../parts/oomp_project_github_sparkfun_qre1113_line_sensor_analog_qre1113_line_sensor_breakout_analog_current/README.md), [fa6d88](../../../../parts/oomp_project_github_sparkfun_spark_fun_qwiic_adxl313_spark_fun_qwiic_adxl313_current/README.md), [aa77f9](../../../../parts/oomp_project_github_adafruit_adafruit_guva_analog_uv_sensor_breakout_pcb_adafruit_guva_uv_sensor_breakout_current/README.md) |
| B03 | Native KiCad, three MQ135 variants and SPI | [8a0ace](../../../../parts/oomp_project_github_soldered_electronics_air_quality_sensor_mq135_breakout_hardware_design_sensor_gas_mq135_breakout_current/README.md), [4bd1af](../../../../parts/oomp_project_github_soldered_electronics_air_quality_sensor_mq135_breakout_qwiic_hardware_design_sensor_gas_mq135_qwiic_current/README.md), [5aa5b4](../../../../parts/oomp_project_github_soldered_electronics_air_quality_sensor_mq135_breakout_with_easy_c_hardware_design_sensor_gas_mq135_easyc_current/README.md), [3530cc](../../../../parts/oomp_project_github_jedp_lis3_dh_breakout_lis3dh_breakout_current/README.md), [af098b](../../../../parts/oomp_project_github_electrolama_tpm_modules_tpm_module_12pin_spi_current/README.md) |
| B04 | MCU, converter, USB, motor and display | [59779d](../../../../parts/oomp_project_github_sparkfun_arduino_pro_mini_328_arduino_pro_mini_current/README.md), [35ae98](../../../../parts/oomp_project_github_adafruit_adafruit_tps62827_pcb_tps62827_3_3_v_buck_converter_current/README.md), [aa39e5](../../../../parts/oomp_project_github_adafruit_adafruit_cp2102_n_friend_pcb_adafruit_cp2102_n_friend_current/README.md), [69ca77](../../../../parts/oomp_project_github_sparkfun_motor_driver_dual_tb6612_fng_spark_fun_motor_driver_tb6612_fng_current/README.md), [4cad27](../../../../parts/oomp_project_github_adafruit_adafruit_0_96_160x80_tft_display_breakout_pcb_adafruit_0_96in_160x80_tft_display_current/README.md) |

Read each full ID from the CSV. B04 includes the Arduino Pro Mini source example. Verify that its circuitry supports the proposed MCU pattern before promoting it. The B01 and B02 controls test whether bus and sensor labels are being inferred too freely. B03 exercises the native KiCad path before it is used at scale.

## First build the unattended workflow

1. **Preflight and freeze.** Verify queue and baseline IDs against the live catalogue. Preserve the snapshot. If the catalogue has changed, isolate changed or absent IDs and list additions separately. Read existing evidence and fingerprints before scheduling work. Keep the ten original cases passing. Treat an existing source example or a search hit as a lead.
2. **Remove current scaling limits.** The existing commands cover ten boards. Replace hardcoded board lists, sheet assumptions, fixed diagram grids and paired-example requirements with manifest-driven selection. Support native KiCad as well as Eagle. Keep verified single examples useful. Give dense boards nested diagrams and sheet-level evidence. Test two layouts with the same circuit, a real circuit difference and a board with no comparable peer.
3. **Control storage and time.** Wave A's Pages rehearsal already used 949,126,947 of 950,000,000 bytes. Store shared assets once, load peer examples on demand and keep self-contained offline downloads separate from Pages. Measure the full staged size before each publication proposal. A hosting limit should never stop local analysis. Rebuild changed boards and affected indexes only. Freeze and compare the output hashes of unrelated boards.
4. **Use a durable ledger.** Use the full project ID as the key. Store primary wave, worker, attempt, input hashes, stage, status, reason, review, artifact hashes, start, finish, duration and next action. Save after each stage. Use leases for interrupted workers and atomic writes for accepted records. Keep an append-only event log. Test an interruption after analysis and rerun a completed B batch unchanged. Do not advance on duplication or lost work.
5. **Harvest every project end to end.** Verify source bytes, hashes, netlists, pad groups and layers. Classify the pattern, interfaces and complexity from the actual circuit. Reconcile BOM matches and candidates. Trace power, passive branches, bus configuration and hidden units. Assign terminals once at leaf level, aggregate nested roles, then compare circuit, component choices, placement, schematic presentation and routing separately. Preserve original reference aliases, unknowns and nominal jumper intent.
6. **Use agents where interpretation matters.** Reuse verified circuit signatures after checking new role bindings and boundary nets. Run deterministic checks locally on every board. Use up to six board workers, two independent circuit reviewers, one visual reviewer and one lead if capacity allows. At lower concurrency run the same roles in turns. Workers write isolated packets. The lead alone allocates shared IDs, merges, builds and publishes locally. Record lessons and add tests. Use fresh workers to retest revised instructions.
7. **Make the checks automatic.** Check every board's inputs, electrical terminal partition, declared shared nets, links, image bounds, interactive highlighting, searchable records and restart behaviour. Review every B board, new family, ambiguous merge, contradictory result and complex hierarchy independently. On later batches visually inspect at least two examples or 10%, whichever is larger, capped at batch size, plus all anomalies. Failed samples trigger review of the affected family. Separate machine, agent, human and hardware review.
8. **Recover and continue.** Retry a transient problem twice. For a deterministic failure record evidence, fix the cause, add a regression and rerun only dependent work. Quarantine affected records if a shared rule fails and keep unrelated families moving. Resume at the next safe checkpoint without asking to advance. Only stop early if no safe independent action remains. Keep unanswered questions together for the final report.

## What counts as finished

- A complete electrical project has verified input provenance, a supported board pattern or a documented new one, exact leaf membership, nested roles, reviewed reuse decisions, routes with scope, regenerated documentation and working search and preview links. Unknown purchased parts can remain explicitly unmatched when circuit membership is established. Track match coverage independently.
- A genuinely non-electrical project requires evidence, a reason and a review. Zero purchasing rows alone are insufficient.
- R contains 49 projects missing only a netlist, two missing only an outline, and two missing both. Check the underlying files first. Recover exports where possible. Publish supported PCB-only evidence with a partial status when a schematic cannot be recovered. Do not infer missing electrical connections, verified hardware or a reviewed ideal.
- At each checkpoint save coverage and timing by board, proposed versus accepted design counts, component backlog, contact sheets, comparisons, searchable records, the system-wide failure list and next work. Final totals must account for every ID with no duplicate primary assignments and no unexplained omissions.

## Capacity and timing

Wave A averaged 250 seconds per evidence packet, including reasoning and handoff. At that rate 1,873 packets would consume about 130 worker-hours before shared builds and independent review. This is a reference calculation. Reuse can lower the cost, while dense and multi-sheet projects can raise it substantially. Measure throughput by source format, complexity, reuse, rework and slowest shared stage after each batch. Forecast from completed projects per wall-clock hour. Re-estimate after B and the first batches of K and L.

## How assignments were chosen

The immutable [survey](../../survey.csv) and local MCP catalogue matched by full and short ID. The ten previous assignments came from [block_search.json](../../block_search.json). Repair flags and the 20 explicit B cases take precedence. Multi-sheet, dense or specialist boards then receive their own queues. Remaining boards are grouped by mechanical or empty BOM cases, host shields, controllers, output devices, sensor candidates, power, interfaces, small breakouts and the mixed remainder. Inferred tags may be wrong. Reclassify with evidence without adding another primary assignment. Preserve a record of any reassignment.

## Restart and correction checks

Run `.\.venv\Scripts\python.exe -m boards.functional_blocks.catalogue.working --resume` from the root. The command reopens the source and review evidence of each closed wave. A completed wave keeps its original generator version. A changed source, receipt or artifact is reported by ID. Unaffected work continues and the command returns an error for unresolved drift. Use `--targets` with the affected short IDs for an intentional change, then repeat electrical review, header generation, source audit, browser checks, visual review and acceptance. Only the lead writes those outputs. Review notes and original decisions remain available for comparison.

Reviewers can run `.\.venv\Scripts\python.exe -m boards.functional_blocks.catalogue.preflight.working J14 --scratch data_not_in_git/blocks_review/j_late` to check a proposal before allocation. Substitute the assigned batch and folder. Verify each reported hash and every evidence warning. Check the exact contact grouping and each host row, including pin pairs which appear only as labels. Leave card-edge sockets and M.2 connectors in their physical categories.

Board corrections retain the original BOM measurements. A listed package match alone cannot establish an exact Schottky diode or a ferrite's impedance and current rating. See [correction evidence](repair/matches) for the original assignment, corrected analysis and independent checks.

## Reading the frozen results

[Closing review](reviews/M.md) · [Board inventory](reconciliation/boards.csv) · [Decisions](reconciliation/decisions.md) · [Component priorities](reconciliation/missing_components.csv) · [Headers by function](../../../../navigation/functional_block/connector/header/BY_FUNCTION.md)

A complete record means the reviewed CAD partition covers its terminals. Fitted parts and physical operation remain unverified. The [repair recheck](reconciliation/repairs.json) explains which earlier recoveries are included. Use the full ID, then the block and reference, when reopening a question.

Use [vendor comparisons](reconciliation/vendor_comparisons.csv) to find implementations of a shared role. Filter the role column, then open the diagram path relative to the repository root. Each row gives one example for that manufacturer, the number of boards, distinct designs, references and nets. SparkFun X is included under SparkFun. Empty schematic or routing signatures mean the earlier record did not include that measurement.

For example, compare the [Adafruit BME680](../../../../parts/oomp_project_github_adafruit_adafruit_bme680_pcb_adafruit_bme680_current/oomp_normalized/presentation/functional_blocks.html#d42e21/B3) sensor block with [SparkFun a1aca7/B2](../../../../parts/oomp_project_github_sparkfun_spark_fun_environmental_sensor_breakout_bme680_qwiic_environmental_bme680_current/oomp_normalized/presentation/functional_blocks.html#a1aca7/B2). The Adafruit block includes IC1 and C1. The SparkFun block includes U1, C1 and C2. The translated bus, pull-ups and control signals are in separate blocks. A common role does not establish interchangeable circuitry.

The [strict comparison file](reconciliation/design_comparisons.csv) requires matching component, terminal and boundary evidence and reports placement, schematic and route variations. Its vendor column retains the source owner labels. The [reservation history](reconciliation/historical_origins.csv) maps older public names to active examples. No variant is automatically an ideal.

