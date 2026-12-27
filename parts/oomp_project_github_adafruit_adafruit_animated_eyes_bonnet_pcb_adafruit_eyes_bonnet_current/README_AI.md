<!-- oomp:reference:start -->
# Adafruit Eyes Bonnet

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_animated_eyes_bonnet_pcb_adafruit_eyes_bonnet_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_animated_eyes_bonnet_pcb_adafruit_eyes_bonnet_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `5bdf11ad391d39ad51be8f7498cbc72bfb605714e17508e9d772ee217ca4b4d5`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_display_breakout_spi_adafruit` · proposed · machine · 144 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_animated_eyes_bonnet_pcb_adafruit_eyes_bonnet_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B2) | Display 1 | SPI0 CE0 selects this panel. DC and RST are common. Check the local 3V contact. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B3) | Display 2 | SPI1 CE2 selects this panel. DC and RST are common. Check the local 3V contact. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B4) | Display 3 | SPI0 CE0 selects this panel. DC and RST are common. Check the local 3V contact. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B5) | Display 4 | SPI1 CE2 selects this panel. DC and RST are common. Check the local 3V contact. |
| [CONN1](oomp_normalized/presentation/functional_blocks.html#B6) | Host fanout | SCL and SDA reach U1. SPI0, TXD, RXD, ALERT and control lines share RPI1. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B7) | 5.0V row | All positions share 5.0V on RPI1. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B8) | 3.3V row | All positions share 3.3V on RPI1. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B9) | GND row | All positions share GND on RPI1. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B10) | GND row | All positions share GND on RPI1. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B11) | 3.3V row | All positions share 3.3V on RPI1. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B12) | ADC inputs | Pins 1 through 4 feed AIN0 through AIN3 on U1. |
| [RPI1](oomp_normalized/presentation/functional_blocks.html#B13) | Pi interface | SPI0 and SPI1 feed the panels. I²C reaches the ADC. TXD and RXD pass through CONN1. |
<!-- catalogue-blocks:end -->
