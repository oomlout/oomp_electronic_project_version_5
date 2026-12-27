<!-- oomp:reference:start -->
# Spark Fun Micro Bit Moto Bit

[Definition](../../config/part_details/oomp_project_github_sparkfun_micro_bit_moto_bit_spark_fun_micro_bit_moto_bit_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_micro_bit_moto_bit_spark_fun_micro_bit_moto_bit_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `8a597f332ab912575a5b3d277bf55afc9233b8570e972766e666d6b3e1e129e7`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_driver_motor_sparkfun` · proposed · machine · 191 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_micro_bit_moto_bit_spark_fun_micro_bit_moto_bit_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J4](oomp_normalized/presentation/functional_blocks.html#B15) | Bridge B outputs | BO1 and BO2 reach U4 bridge B. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B16) | Bridge A outputs | AO1 and AO2 reach U4 bridge A. |
| [J6](oomp_normalized/presentation/functional_blocks.html#B17) | Host analog inputs | ANALOG_0 and ANALOG_1 reach U3 with 3.3V and GND contacts. |
| [J7](oomp_normalized/presentation/functional_blocks.html#B18) | Host mixed I/O | ANALOG_2 and DIGITAL_8 reach U3 with 3.3V and GND contacts. |
| [J8](oomp_normalized/presentation/functional_blocks.html#B19) | Host digital I/O | DIGITAL_12 and DIGITAL_14 reach U3 with 3.3V and GND contacts. |
| [J9](oomp_normalized/presentation/functional_blocks.html#B20) | Servo control | SERVO_15 and SERVO_16 reach U3 with VCC and GND contacts. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B21) | Host I²C | SDA and SCL reach both the micro:bit interface and U1 with 3.3V and GND. |
<!-- catalogue-blocks:end -->
