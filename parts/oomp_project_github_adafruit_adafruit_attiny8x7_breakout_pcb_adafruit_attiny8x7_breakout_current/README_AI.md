<!-- oomp:reference:start -->
# Adafruit ATtiny8x7 Breakout

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_attiny8x7_breakout_pcb_adafruit_attiny8x7_breakout_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_attiny8x7_breakout_pcb_adafruit_attiny8x7_breakout_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `bfbd18f15cbced360c432025b028929abd9d03c73822813e675494c47d97abca`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_avr_adafruit` · proposed · machine · 89 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_attiny8x7_breakout_pcb_adafruit_attiny8x7_breakout_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B1) | I²C access + UART serial | Exposes 0, 1, 2, 3, 5, 6, 7 and more · connects to IC2 ATTINY8X7-MU / CONN3 STEMMA_I2C_QT |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B5) | UPDI programming | Exposes 3.3V, 12, 13, 14, 15, 16, 17 and more · connects to IC2 ATTINY8X7-MU / R1 10k |
<!-- catalogue-blocks:end -->
