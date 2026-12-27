<!-- oomp:reference:start -->
# Spark Fun GNSS Timing ZED F9 T

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_gnss_timing_zed_f9_t_spark_fun_gnss_timing_zed_f9_t_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_gnss_timing_zed_f9_t_spark_fun_gnss_timing_zed_f9_t_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `ceff3cb20ba39f9857eca6af659c3896d57a8bcb3db0020546c33a8a5e1fa7dd`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_gnss_breakout_sparkfun` · proposed · machine · 284 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_gnss_timing_zed_f9_t_spark_fun_gnss_timing_zed_f9_t_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J7](oomp_normalized/presentation/functional_blocks.html#B2) | Mode select I/O | RX and TX share SPI data. SCL also serves as clock and SDA as select. Check mode and any links. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B2) | Shared I2C | SCL and SDA share clock and chip select in SPI mode. Check mode before attaching the bus. |
| [J8](oomp_normalized/presentation/functional_blocks.html#B29) | Mode and ready | D_SEL to R3. TX_READY to R3. |
| [J6](oomp_normalized/presentation/functional_blocks.html#B30) | Timing and control | EXTINT to R9. FENCE_STAT to D8. PPS1_STAT to PPS1. PPS2_STAT to PPS2. ~{RESET} to R3. ~{SAFE} to R3. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B31) | Second UART | 3.3V to U3. GND to U3. RXI2 to J7. TXO2 to J7. |
<!-- catalogue-blocks:end -->
