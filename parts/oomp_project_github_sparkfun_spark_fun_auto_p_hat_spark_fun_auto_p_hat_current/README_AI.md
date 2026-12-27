<!-- oomp:reference:start -->
# Spark Fun Auto p HAT

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_auto_p_hat_spark_fun_auto_p_hat_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_auto_p_hat_spark_fun_auto_p_hat_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `4e3c1c81267de3d8865b5bcdc3e3c0c4ef0ea48963991945d58ea62919a50931`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_shield_robotics_sparkfun` · proposed · machine · 486 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_auto_p_hat_spark_fun_auto_p_hat_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J17](oomp_normalized/presentation/functional_blocks.html#B81) | Encoder reset | ENC_RST joins U4 and the J18 programming pads. |
| [J21](oomp_normalized/presentation/functional_blocks.html#B82) | IMU sync | FSYNC_3.3V reaches Q27 for translation to U7 FSYNC_1.8V. |
| [J22](oomp_normalized/presentation/functional_blocks.html#B83) | Motor reset | MTR_RST joins U6 and J23. |
| [J6](oomp_normalized/presentation/functional_blocks.html#B84) | Encoder IRQ | ENC_INT joins U4 and the Pi header. |
| [J10](oomp_normalized/presentation/functional_blocks.html#B85) | Servo 3 | CH3 reaches U1 alongside SERVO and ground. Verify the servo supply. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B86) | Servo 0 | CH0 reaches U1 alongside SERVO and ground. Verify the servo supply. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B87) | Servo 1 | CH1 reaches U1 alongside SERVO and ground. Verify the servo supply. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B88) | Servo 2 | CH2 reaches U1 alongside SERVO and ground. Verify the servo supply. |
| [J8](oomp_normalized/presentation/functional_blocks.html#B89) | Logic supply | 5V and ground join the PCA9685 supply path. |
| [J11](oomp_normalized/presentation/functional_blocks.html#B90) | Motor power | VIN-MTR and ground provide the external motor rail. Check source selection. |
| [J7](oomp_normalized/presentation/functional_blocks.html#B91) | Servo power | SERVO and ground repeat the rail at J3 through J5 and J10. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B92) | Pi robotics host | SDA and SCL reach U4 and U6 with encoder and IMU interrupts. PI serial and SPI labels alone leave device paths uncertain. |
| [J23](oomp_normalized/presentation/functional_blocks.html#B93) | SWD debug | The source identifies P3.2 as SWD data and P3.3 as clock at U6. Check MTR_RST and 3.3V. |
<!-- catalogue-blocks:end -->
