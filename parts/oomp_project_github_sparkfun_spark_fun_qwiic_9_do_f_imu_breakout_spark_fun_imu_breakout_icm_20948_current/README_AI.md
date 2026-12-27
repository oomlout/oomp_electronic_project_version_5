<!-- oomp:reference:start -->
# Spark Fun IMU Breakout ICM 20948

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_qwiic_9_do_f_imu_breakout_spark_fun_imu_breakout_icm_20948_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_qwiic_9_do_f_imu_breakout_spark_fun_imu_breakout_icm_20948_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `a06ced1ea753edf29732898a3b8287005613589b97f8e766d25e3d4babc4b7a3`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_sensor_breakout_i2c_sparkfun` · proposed · machine · 117 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_qwiic_9_do_f_imu_breakout_spark_fun_imu_breakout_icm_20948_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J3](oomp_normalized/presentation/functional_blocks.html#B12) | IMU host bus options | SCL/SCLK and SDA/SDI share J1 and J2. AD0/SDO and CS complete the SPI option. Grounding AD0 via JP2 precludes SPI per sheet. VIN and GND are exposed. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B13) | IMU auxiliary bus and timing | AUX_DA and AUX_CL reach U2 via Q10 and Q12 with JP3 pull-up options. FSYNC and INT use Q14 and Q16. VIN and GND are present. |

### Signal connections

Each row follows one net. Length covers all track segments on that net, excluding arcs, zones and via barrels.

| Contact | Signal | Direct contacts | Resistor and capacitor branches | Track mm |
|---|---|---|---|---:|
| J3.5 | AD0/SDO_VIN | JP2.2, Q4.3 (D) | R13 2.2k to VIN | 10.74 |
| J3.4 | SCL/SCLK_VIN | J1.4, J2.4, Q6.3 (D) | R15 2.2k to Net-(JP4-Pad3) | 41.34 |
| J3.3 | SDA/SDI_VIN | J1.3, J2.3, Q8.3 (D) | R17 2.2k to Net-(JP4-Pad1) | 40.94 |
| J3.6 | ~{CS}_VIN | Q2.3 (D) | R11 2.2k to VIN | 7.20 |
| J4.5 | AUX_CL_VIN | Q12.3 (D) | R21 2.2k to Net-(JP3-Pad1) | 7.10 |
| J4.4 | AUX_DA_VIN | Q10.3 (D) | R19 2.2k to Net-(JP3-Pad3) | 7.10 |
| J4.3 | FSYNC_VIN | Q14.3 (D) | R23 2.2k to VIN | 7.10 |
| J4.2 | INT_VIN | Q16.3 (D) | R25 2.2k to VIN | 6.99 |
<!-- catalogue-blocks:end -->
