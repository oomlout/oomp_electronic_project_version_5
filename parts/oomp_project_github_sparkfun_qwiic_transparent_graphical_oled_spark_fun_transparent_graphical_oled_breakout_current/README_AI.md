<!-- oomp:reference:start -->
# Spark Fun Transparent Graphical OLED Breakout

[Definition](../../config/part_details/oomp_project_github_sparkfun_qwiic_transparent_graphical_oled_spark_fun_transparent_graphical_oled_breakout_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_qwiic_transparent_graphical_oled_spark_fun_transparent_graphical_oled_breakout_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `83e4b4fa696b9a8d96c3c48229f1ff930d80ed72f54653058c404337879d8077`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_display_breakout_spi_i2c_sparkfun` · proposed · machine · 97 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_qwiic_transparent_graphical_oled_spark_fun_transparent_graphical_oled_breakout_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J3](oomp_normalized/presentation/functional_blocks.html#B4) | Selectable OLED bus | Check JP1 to JP4. SCLK/SCL and SDIN/SDA share the Qwiic pair. CS and DC/SA0 also reach U2. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B14) | OLED reset | RST reaches U2, R3 and C3. |
<!-- catalogue-blocks:end -->
