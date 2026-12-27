<!-- oomp:reference:start -->
# Adafruit Bluefruit LE Shield

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_bluefruit_le_shield_pcb_adafruit_bluefruit_le_shield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_bluefruit_le_shield_pcb_adafruit_bluefruit_le_shield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `df55d7dbd4cea06eec76c251ac9a9d027ce38ed4413de19e7766708b2c11522f`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_radio_shield_spi_adafruit` · proposed · machine · 183 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_bluefruit_le_shield_pcb_adafruit_bluefruit_le_shield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [M1](oomp_normalized/presentation/functional_blocks.html#B17) | Arduino radio interface | ICSP clock and data share the shield rows with D11 to D13 and radio control lines. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B18) | Arduino bus row | SCL/SDA are host taps. D11–13 reach SPI through links. D8 can select BLE. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B19) | Control contacts | BLE_CS reaches the selectable radio interface. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B20) | Control contacts | SCK reaches the selectable radio interface. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B21) | Control contacts | MOSI reaches the selectable radio interface. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B22) | Control contacts | BLE_IRQ reaches the selectable radio interface. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B23) | Control contacts | BLE_RST reaches the selectable radio interface. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B24) | Control contacts | MISO reaches the selectable radio interface. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B25) | Host breakout | A0–5 reach the host. Check the shared pin labels before bus use. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B26) | Digital I/O | D4 and D7 can reach BLE reset and IRQ. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B27) | Power and control | VIN, IOREF, +3V, +5V and reset reach M1. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B28) | Radio debug | SWCLK, SWDIO/RST and FCTRYRST reach U1. |
<!-- catalogue-blocks:end -->
