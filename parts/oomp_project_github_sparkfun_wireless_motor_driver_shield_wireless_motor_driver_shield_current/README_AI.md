<!-- oomp:reference:start -->
# Wireless Motor Driver Shield

[Definition](../../config/part_details/oomp_project_github_sparkfun_wireless_motor_driver_shield_wireless_motor_driver_shield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_wireless_motor_driver_shield_wireless_motor_driver_shield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `23757abeef865770d6f02e60dba030b661c9c2651787cf2fcd8fae1a8cbf2056`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_driver_motor_shield_sparkfun` · proposed · machine · 282 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_wireless_motor_driver_shield_wireless_motor_driver_shield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP14](oomp_normalized/presentation/functional_blocks.html#B33) | Shield contact | A0/SW_RXI to U2. FUSED_IOREF to F4. GND to U1. |
| [JP15](oomp_normalized/presentation/functional_blocks.html#B34) | Shield contact | A1/SW_TXO to U2. FUSED_IOREF to F4. GND to U1. |
| [JP16](oomp_normalized/presentation/functional_blocks.html#B35) | Shield contact | A2 to U2. FUSED_IOREF to F4. GND to U1. |
| [JP17](oomp_normalized/presentation/functional_blocks.html#B36) | Shield contact | A3 to U2. FUSED_IOREF to F4. GND to U1. |
| [JP18](oomp_normalized/presentation/functional_blocks.html#B37) | Shield contact | A4 to U2. FUSED_IOREF to F4. GND to U1. |
| [JP19](oomp_normalized/presentation/functional_blocks.html#B38) | Shield contact | A5 to U2. FUSED_IOREF to F4. GND to U1. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B39) | Power input | GND to U1. Net-(J1-PWR) to J1. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B40) | I2C and power | FUSED_3.3V to U1. GND to U1. SCL to U2. SDA to U2. |
| [JP0](oomp_normalized/presentation/functional_blocks.html#B41) | Shield contact | D0/RXI to U2. GND to U1. PWR_RAIL to JP1. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B42) | Shield contact | D1/TXO to U2. GND to U1. PWR_RAIL to JP0. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B43) | Shield contact | D10 to U2. GND to U1. PWR_RAIL to JP0. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B44) | Shield contact | D11 to U2. GND to U1. PWR_RAIL to JP0. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B45) | Shield contact | D12 to U2. GND to U1. PWR_RAIL to JP0. |
| [JP13](oomp_normalized/presentation/functional_blocks.html#B46) | Shield contact | D13 to U2. GND to U1. PWR_RAIL to JP0. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B47) | Shield contact | D2 to U2. GND to U1. PWR_RAIL to JP0. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B48) | Shield contact | GND to U1. PWMA to U2. PWR_RAIL to JP0. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B49) | Shield contact | AIN1 to U2. GND to U1. PWR_RAIL to JP0. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B50) | Shield contact | AIN2 to U2. GND to U1. PWR_RAIL to JP0. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B51) | Shield contact | GND to U1. PWMB to U2. PWR_RAIL to JP0. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B52) | Shield contact | BIN1 to U2. GND to U1. PWR_RAIL to JP0. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B53) | Shield contact | BIN2 to U2. GND to U1. PWR_RAIL to JP0. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B54) | Shield contact | D9 to U2. GND to U1. PWR_RAIL to JP0. |
| [JP23](oomp_normalized/presentation/functional_blocks.html#B55) | Radio I/O | DIO11 to U1. GND to U1. RSSI to U1. |
| [JP24](oomp_normalized/presentation/functional_blocks.html#B56) | Radio I/O | DIO0 to U1. DIO1 to U1. GND to U1. |
| [JP22](oomp_normalized/presentation/functional_blocks.html#B57) | Motor outputs | AOUT1, AOUT2, BOUT1 and BOUT2 reach U3 at both rows. |
| [JP21](oomp_normalized/presentation/functional_blocks.html#B58) | Motor outputs | AOUT1, AOUT2, BOUT1 and BOUT2 reach U3 at both rows. |
| [U2](oomp_normalized/presentation/functional_blocks.html#B59) | Arduino host | D0 and D1 carry serial. A0 and A1 share software serial. SCL and SDA reach J2. U3 shares motor controls. |
| [U1](oomp_normalized/presentation/functional_blocks.html#B60) | XBee socket | DIN and DOUT carry serial. RSSI and DIO11 reach JP23. Check routing to the selected serial pair. |
<!-- catalogue-blocks:end -->
