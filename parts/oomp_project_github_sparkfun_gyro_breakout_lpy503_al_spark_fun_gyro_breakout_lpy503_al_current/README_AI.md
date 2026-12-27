<!-- oomp:reference:start -->
# Spark Fun Gyro Breakout LPY503 AL

[Definition](../../config/part_details/oomp_project_github_sparkfun_gyro_breakout_lpy503_al_spark_fun_gyro_breakout_lpy503_al_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_gyro_breakout_lpy503_al_spark_fun_gyro_breakout_lpy503_al_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `058be0e2215fbfd46c5c705f8c7631a751dd8620b1f78bcc2fe7da3dff68b4cb`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_sensor_breakout_analog_sparkfun` · proposed · machine · 58 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_gyro_breakout_lpy503_al_spark_fun_gyro_breakout_lpy503_al_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B8) | Gyro outputs | XOUT-4X and ZOUT-4X reach U1 directly with VREF, 3.3V and GND. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B9) | Gyro taps | Filtered XOUT-1X and ZOUT-1X join HP, PD and ST controls on this row. |
<!-- catalogue-blocks:end -->
