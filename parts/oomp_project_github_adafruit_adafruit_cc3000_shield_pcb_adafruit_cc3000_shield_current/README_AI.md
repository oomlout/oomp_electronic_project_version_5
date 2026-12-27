<!-- oomp:reference:start -->
# Adafruit CC3000 shield

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_cc3000_shield_pcb_adafruit_cc3000_shield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_cc3000_shield_pcb_adafruit_cc3000_shield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `b3a9b2d57e8ed20b80ee429bc58c9bcd58d2ba0633acbfa851d9d2807296b964`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_radio_shield_spi_adafruit` · proposed · machine · 210 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_cc3000_shield_pcb_adafruit_cc3000_shield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U$36](oomp_normalized/presentation/functional_blocks.html#B12) | Arduino radio and card bus | SPI clock and data accompany radio and card selects, SPI_IRQ_3V and VBAT_EN_5V. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B14) | SPI and control | SPI clock, MOSI, MISO and CS reach the radio branch. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B15) | Serial access | RXD_3V and TXD_3V reach U1. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B16) | Host breakout | A0–5 reach the host. Check the shared pin labels before bus use. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B17) | SPI and control | SPI clock, MOSI, MISO and CS reach the radio branch. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B18) | Digital I/O | SD_CS, IRQ and VBAT_EN share the Arduino row. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B19) | Power and control | +5V, ground and reset share the host row. |
<!-- catalogue-blocks:end -->
