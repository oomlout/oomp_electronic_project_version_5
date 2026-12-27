<!-- oomp:reference:start -->
# Spark Fun XRP Controller

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_xrp_controller_spark_fun_xrp_controller_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_xrp_controller_spark_fun_xrp_controller_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `b529f5668d037039018465be12d5efc1b59afa353c4e76edd2f5f367d7677883`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_controller_robotics_sparkfun` · proposed · machine · 651 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_xrp_controller_spark_fun_xrp_controller_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J4](oomp_normalized/presentation/functional_blocks.html#B3) | Right drive and I2C | SDA1 and SCL1 join J13. Check U8 right and motor 4 current, fault and reference paths. GPIO24 and GPIO25 join J18. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B4) | Servo and range I/O | I2C0 joins J14. GPIO0 and GPIO1 join the J15 sensor. GPIO6 to GPIO9 serve the servo rows. GPIO10/11 reach U8. |
| [J10](oomp_normalized/presentation/functional_blocks.html#B86) | Servo 3 | GPIO7 on U1 and J5 carries SERVO_3 alongside 5V and ground. |
| [J11](oomp_normalized/presentation/functional_blocks.html#B87) | Servo 4 | GPIO8 on U1 and J5 carries SERVO_4 alongside 5V and ground. |
| [J8](oomp_normalized/presentation/functional_blocks.html#B88) | Servo 1 | GPIO6 on U1 and J5 carries SERVO_1 alongside 5V and ground. |
| [J9](oomp_normalized/presentation/functional_blocks.html#B89) | Servo 2 | GPIO9 on U1 and J5 carries SERVO_2 alongside 5V and ground. |
| [J6](oomp_normalized/presentation/functional_blocks.html#B90) | Motor 3 and sensing | GPIO20 to GPIO22 serve motor 3 and encoder A. GPIO44/45 join J12. Check RUN, ADC_VREF and separate supplies. |
| [J7](oomp_normalized/presentation/functional_blocks.html#B91) | Left drive and power | GPIO30/31 join J16. Check U7 motor current, fault and reference paths. D4 drives NEOPIXEL_OUT. Verify VIN_EN and rails. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B92) | SWD debug | SWDCLK and SWDIO reach U1 with a ground return. The row omits a supply contact. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[D4](oomp_normalized/presentation/functional_blocks.html#B102)

Input side · U1.46

Output side · J7.7
<!-- catalogue-blocks:end -->
