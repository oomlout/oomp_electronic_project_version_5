<!-- oomp:reference:start -->
# SparkFun Allband GNSS RTK Breakout - ZED-X20P (Qwiic)

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_gnss_zed_x20_p_spark_fun_gnss_zed_x20_p_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_gnss_zed_x20_p_spark_fun_gnss_zed_x20_p_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `58c857fbf67ad3b6fb74a87bf8586de959f92129ddb902e6981b12a1f397024c`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_gnss_breakout_sparkfun` · proposed · machine · 284 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_gnss_zed_x20_p_spark_fun_gnss_zed_x20_p_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J3](oomp_normalized/presentation/functional_blocks.html#B3) | Mode select I/O | RX and TX share SPI data. SCL also serves as clock and SDA as select. Check mode and any links. |
| [J9](oomp_normalized/presentation/functional_blocks.html#B3) | Shared I2C | SCL and SDA share clock and chip select in SPI mode. Check mode before attaching the bus. |
| [J11](oomp_normalized/presentation/functional_blocks.html#B30) | Timing and control | 3V3_EN to U2. EVENT to U5. GEO_STAT to U5. PPS to U5. RTK_STAT to U5. ~{RESET} to U5. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B31) | Receiver UART | HV-RX2 and TX2 use distinct paths. Check JP4 for VOUT and confirm permissible levels. |
<!-- catalogue-blocks:end -->
