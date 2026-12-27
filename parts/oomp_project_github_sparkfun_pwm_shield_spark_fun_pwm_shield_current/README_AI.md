<!-- oomp:reference:start -->
# Spark Fun PWM Shield

[Definition](../../config/part_details/oomp_project_github_sparkfun_pwm_shield_spark_fun_pwm_shield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_pwm_shield_spark_fun_pwm_shield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `0032b4cde71af5bef1f39748e026387b6f86e85487926cf9f3b8de42da3df7d0`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_driver_shield_pwm_sparkfun` · proposed · machine · 177 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_pwm_shield_spark_fun_pwm_shield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U1](oomp_normalized/presentation/functional_blocks.html#B24) | Arduino PWM control | SIN and SCLK feed the serial path alongside BLANK, GSCLK and XLAT. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B27) | Control contacts | SOUT, GSCLK, SCLK, XLAT and BLANK reach U3. |
| [J9](oomp_normalized/presentation/functional_blocks.html#B28) | PWM outputs | OUT9 reaches U3 and R15 alongside VCC and ground. |
| [JP0](oomp_normalized/presentation/functional_blocks.html#B29) | PWM outputs | OUT0 reaches U3 and R6 alongside VCC and ground. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B30) | PWM outputs | OUT1 reaches U3 and R7 alongside VCC and ground. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B31) | PWM outputs | OUT10 reaches U3 and R16 alongside VCC and ground. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B32) | PWM outputs | OUT11 reaches U3 and R17 alongside VCC and ground. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B33) | PWM outputs | OUT12 reaches U3 and R18 alongside VCC and ground. |
| [JP13](oomp_normalized/presentation/functional_blocks.html#B34) | PWM outputs | OUT13 reaches U3 and R19 alongside VCC and ground. |
| [JP14](oomp_normalized/presentation/functional_blocks.html#B35) | PWM outputs | OUT14 reaches U3 and R20 alongside VCC and ground. |
| [JP15](oomp_normalized/presentation/functional_blocks.html#B36) | PWM outputs | OUT15 reaches U3 and R21 alongside VCC and ground. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B37) | PWM outputs | OUT2 reaches U3 and R8 alongside VCC and ground. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B38) | PWM outputs | OUT3 reaches U3 and R9 alongside VCC and ground. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B39) | PWM outputs | OUT4 reaches U3 and R10 alongside VCC and ground. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B40) | PWM outputs | OUT5 reaches U3 and R11 alongside VCC and ground. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B41) | PWM outputs | OUT6 reaches U3 and R12 alongside VCC and ground. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B42) | PWM outputs | OUT7 reaches U3 and R13 alongside VCC and ground. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B43) | PWM outputs | OUT8 reaches U3 and R14 alongside VCC and ground. |
| [JP21](oomp_normalized/presentation/functional_blocks.html#B44) | Input supply | VIN reaches S1 with a ground contact. |
<!-- catalogue-blocks:end -->
