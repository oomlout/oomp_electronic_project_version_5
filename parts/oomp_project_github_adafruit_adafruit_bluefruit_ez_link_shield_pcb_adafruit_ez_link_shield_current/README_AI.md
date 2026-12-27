<!-- oomp:reference:start -->
# Adafruit EZ Link Shield

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_bluefruit_ez_link_shield_pcb_adafruit_ez_link_shield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_bluefruit_ez_link_shield_pcb_adafruit_ez_link_shield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `534e6e4531adc9a7635aa09258dd75cf48027273a0b050de1bdc1b918d0bbbfb`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_radio_shield_uart_adafruit` · proposed · machine · 177 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_bluefruit_ez_link_shield_pcb_adafruit_ez_link_shield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U$5](oomp_normalized/presentation/functional_blocks.html#B13) | Arduino radio serial | D0, D1 and reset reach the shield alongside 5 V, ground and the serial routing options. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B14) | Serial and status | SRX and STX reach SW2 alongside DSR_5V and STATE. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B15) | SPI and control | SPI_CLK, CS and both data signals reach the radio. |
| [U$6](oomp_normalized/presentation/functional_blocks.html#B16) | Arduino bus row | Host SCL/SDA, D8–13, AREF and ground pass through. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B17) | Host breakout | A0–5 reach the host. Check the shared pin labels before bus use. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B18) | Serial routing | D0 and D1 reach SW2 alongside host digital pins. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B19) | Power and control | Host supply and reset contacts. |
<!-- catalogue-blocks:end -->
