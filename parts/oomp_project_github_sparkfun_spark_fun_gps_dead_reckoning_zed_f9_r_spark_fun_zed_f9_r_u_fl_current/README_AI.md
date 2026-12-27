<!-- oomp:reference:start -->
# Spark Fun ZED F9 R u FL

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_gps_dead_reckoning_zed_f9_r_spark_fun_zed_f9_r_u_fl_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_gps_dead_reckoning_zed_f9_r_spark_fun_zed_f9_r_u_fl_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `93cf8082c043167cf86709cffb2de1a3872c10f76dd618107a4d6fcf0cccb775`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_gnss_dead_reckoning_sparkfun` · proposed · machine · 292 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_gps_dead_reckoning_zed_f9_r_spark_fun_zed_f9_r_u_fl_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J6](oomp_normalized/presentation/functional_blocks.html#B3) | Timing and I2C | SCL/CLK and SDA/CS share J5. INT, PPS and TX_READY are separate. Check reset and safe boot. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B3) | Mode select I/O | RXI and TXO share SPI data. SCL/CLK and SDA/CS are mode dependent. DIR+ and WT+ feed the wheel interface. |
| [J7](oomp_normalized/presentation/functional_blocks.html#B38) | Second UART | GND to U1. RXI2 to R10. TXO2 to R10. |
<!-- catalogue-blocks:end -->
