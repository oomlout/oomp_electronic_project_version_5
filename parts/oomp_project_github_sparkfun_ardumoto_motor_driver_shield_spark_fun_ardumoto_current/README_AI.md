<!-- oomp:reference:start -->
# Spark Fun Ardumoto

[Definition](../../config/part_details/oomp_project_github_sparkfun_ardumoto_motor_driver_shield_spark_fun_ardumoto_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_ardumoto_motor_driver_shield_spark_fun_ardumoto_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `e60feb50aaa741ab2d10dfc3a88dcf9630d9307d5885b9bd15e6004e8ee9cfde`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_driver_motor_sparkfun` · proposed · machine · 188 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_ardumoto_motor_driver_shield_spark_fun_ardumoto_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U1](oomp_normalized/presentation/functional_blocks.html#B23) | Arduino motor shield | D2/8, D3/9, D4/7 and D10/11 feed direction and PWM selectors. A0-5 pass to J3. VCCIO selection uses JP11. SDA/SCL are open. |
| [J11](oomp_normalized/presentation/functional_blocks.html#B24) | PWMA access | Single pad shared with U2 PWMA. Check JP2 before applying external control. |
| [J12](oomp_normalized/presentation/functional_blocks.html#B25) | PWMB access | Single pad shared with U2 PWMB. Check JP4 before applying external control. |
| [J13](oomp_normalized/presentation/functional_blocks.html#B26) | IN4 access | Single pad shared with U2 IN4. Check JP7 before applying external control. |
| [J14](oomp_normalized/presentation/functional_blocks.html#B27) | IN2 access | Single pad shared with U2 IN2. Check JP6 before applying external control. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B28) | IN1 access | Single pad shared with U2 IN1. Check JP5 before applying external control. |
| [J6](oomp_normalized/presentation/functional_blocks.html#B29) | IN3 access | Single pad shared with U2 IN3. Check JP8 before applying external control. |
| [J9](oomp_normalized/presentation/functional_blocks.html#B30) | Motor supply | VIN and ground shared with J10 and the host. |
| [J15](oomp_normalized/presentation/functional_blocks.html#B31) | Reference pair | U1 AREF and ground for external reference access. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B32) | Current sense B | U2 SENB and ground. Source describes a cuttable short. Verify the copper state before measurement. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B33) | Current sense A | U2 SENA and ground. Source describes a cuttable short. Verify the copper state before measurement. |
| [J8](oomp_normalized/presentation/functional_blocks.html#B34) | Motor outputs | U2 OUT1-4 are also available at J7. Each has two clamp diodes. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B35) | Analog row | U1 A0-5 extend to this row on six separate unnamed nets. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B36) | High digital row | U1 D8-13 including D8/9/10/11 options for JP1, JP2 and JP4. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B37) | Power row | U1 VIN, 3.3V, 5V, IOREF, reset and returns shared with the shield supply networks. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B38) | Low digital row | U1 D0-7 with D2/3/4/7 options for direction and PWM on JP1-3. |
<!-- catalogue-blocks:end -->
