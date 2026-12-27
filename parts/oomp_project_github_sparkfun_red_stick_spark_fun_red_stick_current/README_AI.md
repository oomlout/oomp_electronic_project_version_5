<!-- oomp:reference:start -->
# Spark Fun Red Stick

[Definition](../../config/part_details/oomp_project_github_sparkfun_red_stick_spark_fun_red_stick_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_red_stick_spark_fun_red_stick_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `2d5095e9ecde92ce927812db0d8c650c0c457259eacdd65a0b9734dd49d13d24`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_avr_sparkfun` · partial · machine · 152 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Check FTS31XS-U value against FT231XS library device.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_red_stick_spark_fun_red_stick_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP8](oomp_normalized/presentation/functional_blocks.html#B19) | UART serial | Connect serial transmit and receive lines · Exposes GND, RXI, TXO, VCC · connects to U2 ATMEGA328P_TQFP |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B20) | Additional analog inputs | A6 and A7 extend the A0 to A5 row on JP3. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B21) | Battery access | Access the battery connections · Exposes GND, VBAT |
<!-- catalogue-blocks:end -->
