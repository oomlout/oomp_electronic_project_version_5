<!-- oomp:reference:start -->
# Spark Fun Artemis Open Log

[Definition](../../config/part_details/oomp_project_github_sparkfun_open_log_artemis_spark_fun_artemis_open_log_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_open_log_artemis_spark_fun_artemis_open_log_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `2cd247d870d0603a36396ed59054e39ee634dc1e6038e2b8fa3e553c26b5a11e`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_data_logger_artemis_sparkfun` · proposed · machine · 300 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_open_log_artemis_spark_fun_artemis_open_log_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J7](oomp_normalized/presentation/functional_blocks.html#B53) | Reset | ARTEMIS_~{RESET} to U8. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B54) | Battery leads | GND to U1. V_BATT to U2. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B55) | Enable strap | GND to U1. VREG_EN to U3. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B56) | ADC and UART | AD12/TX1 and AD13/RX1 share the row with AD11 and AD32. |
| [J14](oomp_normalized/presentation/functional_blocks.html#B57) | SWD debug | ARTEMIS_SWDCK and ARTEMIS_SWDIO reach U8 with SWO and reset. |
<!-- catalogue-blocks:end -->
