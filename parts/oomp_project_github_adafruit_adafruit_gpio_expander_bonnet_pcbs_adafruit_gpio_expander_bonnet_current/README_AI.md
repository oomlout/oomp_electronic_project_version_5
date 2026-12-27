<!-- oomp:reference:start -->
# Adafruit GPIO Expander Bonnet

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_gpio_expander_bonnet_pcbs_adafruit_gpio_expander_bonnet_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_gpio_expander_bonnet_pcbs_adafruit_gpio_expander_bonnet_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `e52918a511440f4359e1691bb0866e092eeb268c18cdae3838e922333d74d3c8`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_interface_shield_i2c_adafruit` · proposed · machine · 221 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_gpio_expander_bonnet_pcbs_adafruit_gpio_expander_bonnet_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP9](oomp_normalized/presentation/functional_blocks.html#B1) | I²C access | SCL_3V and SDA_3V reach the low side of Q1/2. |
| [PIN1](oomp_normalized/presentation/functional_blocks.html#B18) | Pi buses and GPIO | SPI clock and data, SCL/SDA, RXD/TXD and GPIO share the Pi host nets. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B19) | Ground access | Shared contacts on GND. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B20) | Power rails | Shared contacts on 3.3V. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B21) | Digital I/O | GPIO20 and GPIO21 reach the Pi. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B22) | Power rails | Shared contacts on 5.0V. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B23) | Control contacts | INTA and INTB reach IC1 with separate pull-ups. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B24) | Digital I/O | GPA0 through GPA7 reach IC1. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B25) | Digital I/O | GPB0 through GPB7 reach IC1. Pin 1 follows original GPB0. |
| [RPI1](oomp_normalized/presentation/functional_blocks.html#B26) | Pi expander bus | SCL_3V and SDA_3V serve the expander. The 3.3VPI label has no other endpoint. |
<!-- catalogue-blocks:end -->
