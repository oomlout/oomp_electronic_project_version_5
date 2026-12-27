<!-- oomp:reference:start -->
# ludus Proto Shield

[Definition](../../config/part_details/oomp_project_github_sparkfun_ludus_proto_shield_ludus_proto_shield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_ludus_proto_shield_ludus_proto_shield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `a75fdd53af284678773ac3d382608981949cd9a7807fa17b5b8a93c715c76e01`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_motor_shield_parallel_sparkfun` · proposed · machine · 188 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_ludus_proto_shield_ludus_proto_shield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U1](oomp_normalized/presentation/functional_blocks.html#B12) | Arduino motor controls | AIN1, AIN2, BIN1 and BIN2 set direction alongside PWMA and PWMB. |
| [JP14](oomp_normalized/presentation/functional_blocks.html#B13) | Host A0 | A0 shares this row with ground and the S1 selected supply. |
| [JP15](oomp_normalized/presentation/functional_blocks.html#B14) | Host A1 | A1 shares this row with ground and the S1 selected supply. |
| [JP16](oomp_normalized/presentation/functional_blocks.html#B15) | Host A2 | A2 shares this row with ground and the S1 selected supply. |
| [JP17](oomp_normalized/presentation/functional_blocks.html#B16) | Host A3 | A3 shares this row with ground and the S1 selected supply. |
| [JP18](oomp_normalized/presentation/functional_blocks.html#B17) | Host A4 | A4 shares this row with ground and the S1 selected supply. |
| [JP19](oomp_normalized/presentation/functional_blocks.html#B18) | Host A5 | A5 shares this row with ground and the S1 selected supply. |
| [JP0](oomp_normalized/presentation/functional_blocks.html#B19) | Host D0 | D0 shares this row with ground and the S2 selected supply. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B20) | Host D1 | D1 shares this row with ground and the S2 selected supply. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B21) | Host D10 | D10 shares this row with ground and the S2 selected supply. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B22) | Host D11 | D11 shares this row with ground and the S2 selected supply. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B23) | Host D12 | D12 shares this row with ground and the S2 selected supply. |
| [JP13](oomp_normalized/presentation/functional_blocks.html#B24) | Host D13 | D13 shares this row with ground and the S2 selected supply. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B25) | Host D2 | D2 shares this row with ground and the S2 selected supply. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B26) | Host PWMA | PWMA shares this row with ground and the S2 selected supply. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B27) | Host AIN1 | AIN1 shares this row with ground and the S2 selected supply. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B28) | Host AIN2 | AIN2 shares this row with ground and the S2 selected supply. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B29) | Host PWMB | PWMB shares this row with ground and the S2 selected supply. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B30) | Host BIN1 | BIN1 shares this row with ground and the S2 selected supply. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B31) | Host BIN2 | BIN2 shares this row with ground and the S2 selected supply. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B32) | Host D9 | D9 shares this row with ground and the S2 selected supply. |
| [JP22](oomp_normalized/presentation/functional_blocks.html#B33) | I²C access | SCL_I2C_PORT and SDA_I2C_PORT share SJ3 and SJ4 with host choices. |
| [JP23](oomp_normalized/presentation/functional_blocks.html#B34) | Motor outputs | AOUT1/2 and BOUT1/2 reach the bridge and opposing LED pairs. |
| [JP20](oomp_normalized/presentation/functional_blocks.html#B35) | I²C access | SCL_I2C_PORT and SDA_I2C_PORT share SJ3 and SJ4 with host choices. |
| [JP21](oomp_normalized/presentation/functional_blocks.html#B36) | Motor outputs | AOUT1/2 and BOUT1/2 reach the bridge and opposing LED pairs. |
<!-- catalogue-blocks:end -->
