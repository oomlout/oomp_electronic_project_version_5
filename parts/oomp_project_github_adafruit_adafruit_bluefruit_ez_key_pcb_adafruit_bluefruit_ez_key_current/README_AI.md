<!-- oomp:reference:start -->
# Adafruit Bluefruit EZ Key

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_bluefruit_ez_key_pcb_adafruit_bluefruit_ez_key_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_bluefruit_ez_key_pcb_adafruit_bluefruit_ez_key_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `41ea85d5eb9cbc40b3a6597ce2c3b0dac6796e48dd536c62466a7d79abbfabd9`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_radio_keyboard_adafruit` · proposed · machine · 93 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_bluefruit_ez_key_pcb_adafruit_bluefruit_ez_key_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B8) | Serial and pairing | TXD and RXD_5V share RESET, PAIR_2, ACT_LED and RTS. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B9) | Key inputs | The row runs from PIO_11 on pin 1 to PIO_0 on pin 12 of the row. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B10) | SPI and control | CLK, MOSI, MISO and CS reach U1. |
<!-- catalogue-blocks:end -->
