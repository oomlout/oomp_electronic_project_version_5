<!-- oomp:reference:start -->
# 32 U4 Breakout

[Definition](../../config/part_details/oomp_project_github_sparkfun_32_u4_breakout_board_32_u4_breakout_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_32_u4_breakout_board_32_u4_breakout_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `e9dd79f2d1e0208c9f136eb9c864aea47eaf27b39cd42dd8b6b45d8e64b44e06`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_avr_sparkfun` · proposed · machine · 126 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_32_u4_breakout_board_32_u4_breakout_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B13) | Digital I/O | Connect external digital inputs or outputs · Exposes PB0, PB4, PB5, PB6, PB7, PE6 · connects to U1 ATMEGA32U4 |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B14) | I²C access + UART serial | Exposes 3.3V, 5V, GND, PD4, PD5, PD6, PD7 and more · connects to U1 ATMEGA32U4 |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B15) | Digital I/O | Connect external digital inputs or outputs · Exposes 3.3V, 5V, GND, PC6, PC7, PF0, PF1 and more · connects to U1 ATMEGA32U4 |
<!-- catalogue-blocks:end -->
