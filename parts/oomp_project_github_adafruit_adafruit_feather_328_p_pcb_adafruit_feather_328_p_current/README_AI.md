<!-- oomp:reference:start -->
# Adafruit Feather 328 P

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_feather_328_p_pcb_adafruit_feather_328_p_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_feather_328_p_pcb_adafruit_feather_328_p_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `aaf05713e65bdd99f58e4439f75ba0326fafea37f0a007300a03a9397d4c31aa`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_avr_adafruit` · proposed · machine · 173 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_feather_328_p_pcb_adafruit_feather_328_p_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B15) | I²C access | Connect a controller to the clock and data pair · Exposes A4/SDA, A5/SCL, D2, D3, D4, D5, D6 and more · connects to IC2 ATMEGA328P / U2 AP2112-3.3 |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B16) | SPI access + UART serial | Exposes 3.3V, A0, A1, A2, A3, A6, A7 and more · connects to IC2 ATMEGA328P / SW2 KMR2 |
<!-- catalogue-blocks:end -->
