<!-- oomp:reference:start -->
# Raspi Robot Board

[Definition](../../config/part_details/oomp_project_github_sparkfun_raspi_robot_raspi_robot_board_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_raspi_robot_raspi_robot_board_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `23c4a214861057da90eb9fca774faaeda343ce0a7088cd81ccc6dd7933fc8fe9`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_driver_sparkfun` · proposed · machine · 108 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_raspi_robot_raspi_robot_board_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP8](oomp_normalized/presentation/functional_blocks.html#B3) | Host serial | TX reaches JP9 directly. Pin 2 reaches RX via 270 ohms and GND via 470 ohms. Pin 3 is VCC. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B8) | Host I²C | SDA and SCL reach JP9 pins 3 and 5. Pins 1 and 4 are 3.3V and ground. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B9) | Inverter output 1 | IC3 gate C output reaches pin 1. Pin 2 carries VCC. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B10) | Inverter output 2 | IC3 gate D output reaches pin 1. Pin 2 carries VCC. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B11) | Robot host | SDA/SCL, TX/RX, switch and LED lines, C/D, bridge enables and 1A/3A reach the host. VCC differs from 3.3V. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B12) | Switch 1 | SW1 reaches JP9 and a 1k pull to 3.3V via R3. Pin 1 is ground. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B13) | Switch 2 | SW2 reaches JP9 and a 1k pull to 3.3V via R4. Pin 1 is ground. |
<!-- catalogue-blocks:end -->
