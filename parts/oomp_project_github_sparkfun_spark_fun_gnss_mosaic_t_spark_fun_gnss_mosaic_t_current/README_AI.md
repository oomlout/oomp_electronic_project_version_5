<!-- oomp:reference:start -->
# SparkFun Timing GNSS Breakout - mosaic-T

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_gnss_mosaic_t_spark_fun_gnss_mosaic_t_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_gnss_mosaic_t_spark_fun_gnss_mosaic_t_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `d612c47d4f386182e682574fbda6ee8e64628e204989fb91259d5e0e4093b346`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_gnss_timing_sparkfun` · proposed · machine · 460 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_gnss_mosaic_t_spark_fun_gnss_mosaic_t_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J3](oomp_normalized/presentation/functional_blocks.html#B26) | GNSS controls | ON_OFF, RESET, RDY, PMIC_ON_REQ and status lines reach U1. Check VIN, VBATT, VUSB and 3.3V separately. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B27) | UART and timing | RX/TX 1, 2 and 4 reach U1. PPS uses U2. EVENT_A and EVENT_B use R8 and R9. Check handshakes on 1 and 2. |
<!-- catalogue-blocks:end -->
