<!-- oomp:reference:start -->
# Spark Fun Watershed Monitor

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_watershed_monitor_spark_fun_watershed_monitor_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_watershed_monitor_spark_fun_watershed_monitor_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `60b60f998ea0e58fa4faa68ceed3a98124a40040642ae587999cae198efeeb80`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_data_logger_environment_sparkfun` · proposed · machine · 414 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_watershed_monitor_spark_fun_watershed_monitor_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J8](oomp_normalized/presentation/functional_blocks.html#B5) | I2C and power | 3.3V to U1. ESP_IO21/SDA to U1. ESP_IO22/SCL to U1. GND to ICM_ADR0. |
| [J11](oomp_normalized/presentation/functional_blocks.html#B76) | Supply rails | 5V to U3. GND to ICM_ADR0. |
| [J6](oomp_normalized/presentation/functional_blocks.html#B77) | Battery leads | GND to ICM_ADR0. V_BATT to U3. |
<!-- catalogue-blocks:end -->
