<!-- oomp:reference:start -->
# Spark Fun GPS RTK Surveyor

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_rtk_surveyor_spark_fun_gps_rtk_surveyor_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_rtk_surveyor_spark_fun_gps_rtk_surveyor_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `1698d8b9cb93944f0b09f654df3ffb07eafc7aa4d9f4ffd3b385b21c7b4120c1`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_gnss_rtk_sparkfun` · proposed · machine · 446 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_rtk_surveyor_spark_fun_gps_rtk_surveyor_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J17](oomp_normalized/presentation/functional_blocks.html#B4) | I2C expansion | ESP21/SDA and ESP22/SCL share the Qwiic pair with J4 and the internal connector. |
| [J10](oomp_normalized/presentation/functional_blocks.html#B48) | Battery rail | V_BATT and GND join the fuel gauge path. Verify charging and the link to J8. |
| [J14](oomp_normalized/presentation/functional_blocks.html#B49) | ESP32 enable | ESP32_EN and ground allow control of the ESP32 enable line. |
| [J15](oomp_normalized/presentation/functional_blocks.html#B50) | Receiver serial 1 | ZED-RXI1 and ZED-TXO1 also reach the serial selector. Check the switch state. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B51) | GNSS status | Fence and RTK status reach U3 through R4. Check the 3.3V rail. |
| [J11](oomp_normalized/presentation/functional_blocks.html#B52) | Receiver serial 2 | ZED-RXI2 and ZED-TXO2 share J9 and reach U3 via R4. Check 5V. |
| [J12](oomp_normalized/presentation/functional_blocks.html#B53) | Selectable data | J2 shares these contacts. ZED_CONTROL selects serial or reset and PPS. Check SERIAL1_CONNECTION before use. |
| [J18](oomp_normalized/presentation/functional_blocks.html#B54) | GNSS setup | TX ready, D_SEL, reset, PPS and SAFE provide receiver control and status. Verify resistor paths and boot state. |
<!-- catalogue-blocks:end -->
