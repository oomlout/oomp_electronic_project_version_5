<!-- oomp:reference:start -->
# SparkFun Quadband GNSS RTK with Heading Breakout - LG580P (Qwiic)

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_gnss_lg580_p_spark_fun_gnss_lg580_p_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_gnss_lg580_p_spark_fun_gnss_lg580_p_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `6138cfe6a01efbb962dc78c45a4bdff802c61db28722a451cc6117400b20e303`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_gnss_breakout_sparkfun` · proposed · machine · 251 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_gnss_lg580_p_spark_fun_gnss_lg580_p_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J9](oomp_normalized/presentation/functional_blocks.html#B3) | I2C and power | 3.3V to U2. GND to U1. SCL to U3. SDA to U3. |
| [J10](oomp_normalized/presentation/functional_blocks.html#B34) | Timing and control | 3V3_EN to U2. EVENT to U3. PPS to U3. RTK_STAT to U3. ~{RESET} to U3. ~{SDRY} to U3. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B35) | Receiver UART | RXD2 and TXD2 also reach J6. Check JP1 before using the supply contact. |
| [J6](oomp_normalized/presentation/functional_blocks.html#B36) | Serial and SPI | RXD2 and TXD2 share J2. Separate PICO, POCI, SCK and CS connect to U3. |
<!-- catalogue-blocks:end -->
