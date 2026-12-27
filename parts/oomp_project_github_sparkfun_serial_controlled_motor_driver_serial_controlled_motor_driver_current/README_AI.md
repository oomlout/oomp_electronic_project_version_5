<!-- oomp:reference:start -->
# Serial Controlled Motor Driver

[Definition](../../config/part_details/oomp_project_github_sparkfun_serial_controlled_motor_driver_serial_controlled_motor_driver_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_serial_controlled_motor_driver_serial_controlled_motor_driver_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `786096a255cf232ff32ea73aed90ffa3422729e4d2e240ba77ca2f74cde857ff`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_driver_motor_sparkfun` · proposed · machine · 146 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_serial_controlled_motor_driver_serial_controlled_motor_driver_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B20) | Bridge A outputs | DNP row carries U2 AOUT1 and AOUT2. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B21) | Selectable serial bus | DNP row shares TX/SDA/MISO and RX/SCL/MOSI at U1. CLK_IN and SS_IN support SPI. Check mode and JP6. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B22) | Bridge B outputs | DNP row carries U2 BOUT1 and BOUT2. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B23) | Expansion and configuration | DNP row has SDA_OUT, SCL_OUT, CONFIG_IN and CONFIG_OUT on U1. Check JP7 pull-ups. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B24) | Bridge supply | Both DNP contacts share VIN with U2 and the regulator. |
| [J6](oomp_normalized/presentation/functional_blocks.html#B25) | Bridge return | Both DNP contacts share GND with U2. |
| [J7](oomp_normalized/presentation/functional_blocks.html#B26) | Logic supply | DNP contact shares VCC with U2 logic. JP5 selects local regulator feed. |
<!-- catalogue-blocks:end -->
