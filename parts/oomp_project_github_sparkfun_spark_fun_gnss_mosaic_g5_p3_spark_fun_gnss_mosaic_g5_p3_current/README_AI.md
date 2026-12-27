<!-- oomp:reference:start -->
# SparkFun Allband GNSS RTK Breakout - mosaic-G5 P3

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_gnss_mosaic_g5_p3_spark_fun_gnss_mosaic_g5_p3_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_gnss_mosaic_g5_p3_spark_fun_gnss_mosaic_g5_p3_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `e673e7665d38766617d3e9fbfa4a24b408cf09706edd9ac5d18634807acbc51d`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_gnss_breakout_sparkfun` · proposed · machine · 255 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_gnss_mosaic_g5_p3_spark_fun_gnss_mosaic_g5_p3_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J2](oomp_normalized/presentation/functional_blocks.html#B23) | Receiver UART | HV-RX2 and TX2 use distinct paths. Check JP4 for VOUT and confirm permissible levels. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B24) | Timing and control | 3.3V to U2. EVENTA to U3. EVENTB to U3. GND to U1. GPIO1 to U3. GPIO2 to U3. PPS1 to U3. PPS2 to U3. ~{RESET} to U3. |
| [J6](oomp_normalized/presentation/functional_blocks.html#B25) | Dual UART | RX1/TX1 and RX2/TX2 reach U3. RTS2 and CTS2 support flow control. Check 3V3_EN. |
<!-- catalogue-blocks:end -->
