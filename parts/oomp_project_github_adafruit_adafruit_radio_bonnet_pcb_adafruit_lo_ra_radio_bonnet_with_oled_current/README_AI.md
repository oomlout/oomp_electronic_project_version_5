<!-- oomp:reference:start -->
# Adafruit Lo Ra Radio Bonnet with OLED

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_radio_bonnet_pcb_adafruit_lo_ra_radio_bonnet_with_oled_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_radio_bonnet_pcb_adafruit_lo_ra_radio_bonnet_with_oled_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `cbc5403330cb66c33c6b3b3c2d980dca4bc8eb4c559d19ce5553d5e06929efdc`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_radio_shield_spi_adafruit` · proposed · machine · 216 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_radio_bonnet_pcb_adafruit_lo_ra_radio_bonnet_with_oled_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP6](oomp_normalized/presentation/functional_blocks.html#B14) | Antenna feed | ANT reaches U4 and X1. |
| [CONN1](oomp_normalized/presentation/functional_blocks.html#B15) | Pi buses and GPIO | SPI clock and data, SCL/SDA, RXD/TXD and GPIO share the Pi host nets. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B16) | Host rails | 5.0V, RPI_3.3V and ground. Keep RPI_3.3V distinct from the local regulator output. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B17) | Radio SPI | RFM_SCK, MOSI, MISO, select and reset reach U4 on the module side of the links. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B18) | Radio DIO | DIO0 through DIO4 reach U4. DIO0–2 have Pi links. |
| [RPI1](oomp_normalized/presentation/functional_blocks.html#B19) | Pi radio and OLED buses | Radio SPI and OLED SCL and SDA share the Pi rows. Check the fitted radio and links. |
<!-- catalogue-blocks:end -->
