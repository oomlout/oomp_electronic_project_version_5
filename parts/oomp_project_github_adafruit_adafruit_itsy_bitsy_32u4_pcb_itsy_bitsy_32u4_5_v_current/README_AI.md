<!-- oomp:reference:start -->
# Itsy Bitsy 32u4 5 V

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_itsy_bitsy_32u4_pcb_itsy_bitsy_32u4_5_v_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_itsy_bitsy_32u4_pcb_itsy_bitsy_32u4_5_v_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `af0c87ba1c025b3bbfe254bc4d03e3d64ceb901905f73b4be75610345cd8e70d`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_avr_adafruit` · proposed · machine · 124 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_itsy_bitsy_32u4_pcb_itsy_bitsy_32u4_5_v_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B11) | I²C access | Connect a controller to the clock and data pair · Exposes D0, D1, D5, D7, D9, D10, D11 and more · connects to IC1 ATMEGA32U4-MU |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B12) | SPI access | Access the synchronous serial bus · Exposes +5V, 3.3V, A0, A1, A2, A3, A4 and more · connects to IC1 ATMEGA32U4-MU / SW1 SPST_TACT-KMR2 |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B13) | Digital I/O | Connect external digital inputs or outputs · Exposes D4, D6, D8, EN, GND · connects to IC1 ATMEGA32U4-MU / U2 MIC5225-5.0 |
<!-- catalogue-blocks:end -->
