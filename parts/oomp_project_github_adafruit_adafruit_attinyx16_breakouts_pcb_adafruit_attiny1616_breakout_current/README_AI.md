<!-- oomp:reference:start -->
# Adafruit ATtiny1616 Breakout

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_attinyx16_breakouts_pcb_adafruit_attiny1616_breakout_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_attinyx16_breakouts_pcb_adafruit_attiny1616_breakout_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `acbadd654162a299d88fdcbff528dcd6163d84887a2b8bf5f32cdc774995f9f6`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_avr_adafruit` · proposed · machine · 81 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_attinyx16_breakouts_pcb_adafruit_attiny1616_breakout_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B1) | I²C access + UART serial | Exposes 0, 1, 2, 3, 4, 5, RXD and more · connects to X1 ATTINY8X6_QFN / CONN3 STEMMA_I2C_QT |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B5) | UPDI programming | Exposes 3.3V, 11, 12, 13, 14, 15, 16 and more · connects to X1 ATTINY8X6_QFN / R1 10K |
<!-- catalogue-blocks:end -->
