<!-- oomp:reference:start -->
# ESP32 BLDC Motor Driver

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_io_t_brushless_motor_driver_esp32_bldc_motor_driver_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_io_t_brushless_motor_driver_esp32_bldc_motor_driver_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `b09878a2d8d94843649da517dc0ad93962e1deae55954ff293368b1c07e0eaab`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_driver_bldc_sparkfun` · proposed · machine · 362 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_io_t_brushless_motor_driver_esp32_bldc_motor_driver_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J4](oomp_normalized/presentation/functional_blocks.html#B6) | Sensor I/O | ESP_21 and ESP_22 share SDA and SCL with J7. TP_A0 and TP_A1 are analog access. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B48) | Motor control | MOTOR_EN, CURR_SENSE and INT_MAG accompany AUX1, AUX2 and reset. Check QPWR and LED sharing. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B49) | Supply rails | 3.3V to U10. GND to U1. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[STAT0](oomp_normalized/presentation/functional_blocks.html#B55)

Input side · J5.6, TP1.1, U3.24

Output side · TP2.1
<!-- catalogue-blocks:end -->
