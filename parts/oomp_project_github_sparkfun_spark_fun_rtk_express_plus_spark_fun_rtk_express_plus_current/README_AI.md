<!-- oomp:reference:start -->
# Spark Fun RTK Express Plus

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_rtk_express_plus_spark_fun_rtk_express_plus_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_rtk_express_plus_spark_fun_rtk_express_plus_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `96721b4baebc432898f7daaf5c7eea2e63f3e6997e9aed31cd3d9eed9ce19052`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_gnss_rtk_sparkfun` · proposed · machine · 514 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_rtk_express_plus_spark_fun_rtk_express_plus_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J17](oomp_normalized/presentation/functional_blocks.html#B4) | I2C expansion | ESP21/SDA and ESP22/SCL share the Qwiic pair with J4 and the internal connector. |
| [J18](oomp_normalized/presentation/functional_blocks.html#B60) | Accelerometer IRQ | ESP_4/ACCEL_INT joins U13. Check the external interrupt load. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B61) | GNSS status | Fence and RTK status reach U11 through R25. The two contacts omit supply and ground. |
| [J10](oomp_normalized/presentation/functional_blocks.html#B62) | Battery rail | V_BATT and GND join the fuel gauge path. Verify charging and the link to J8. |
| [J14](oomp_normalized/presentation/functional_blocks.html#B63) | ESP32 enable | ESP32_EN and ground allow control of the ESP32 enable line. |
| [J15](oomp_normalized/presentation/functional_blocks.html#B64) | Receiver serial 1 | ESP16 and ESP17 reach U11 via R2. U1 shares both serial signals. |
| [J11](oomp_normalized/presentation/functional_blocks.html#B65) | Receiver serial 2 | ZED-RXI2 and ZED-TXO2 share J9 and reach U11 via R4. Check VOUT. |
| [J12](oomp_normalized/presentation/functional_blocks.html#B66) | Selectable data | J2 parallels EXTERNAL_DATA_IN and OUT. U1 selects serial, I2C, analog or timing paths. Check MUX_A and MUX_B. |
| [J7](oomp_normalized/presentation/functional_blocks.html#B67) | Panel contacts | Charge indicator resistor, setup button, POWER_BTN and ground also reach the panel flex. |
| [J6](oomp_normalized/presentation/functional_blocks.html#B68) | GNSS setup | TX ready, D_SEL, reset, PPS and SAFE provide receiver control and status. Verify resistor paths and boot state. |
<!-- catalogue-blocks:end -->
