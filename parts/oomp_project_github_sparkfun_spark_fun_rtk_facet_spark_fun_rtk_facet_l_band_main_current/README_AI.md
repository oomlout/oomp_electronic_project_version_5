<!-- oomp:reference:start -->
# Spark Fun RTK Facet L Band Main

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_rtk_facet_spark_fun_rtk_facet_l_band_main_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_rtk_facet_spark_fun_rtk_facet_l_band_main_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `e4be8632be7eb9fe8eedf7f2a6e091817b3237ae4ca3a4620c6aa75667879e99`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_gnss_rtk_sparkfun` · partial · machine · 530 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm U8 population. The NEO option requires USB2513 or higher per the drawing.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_rtk_facet_spark_fun_rtk_facet_l_band_main_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J3](oomp_normalized/presentation/functional_blocks.html#B94) | Receiver return | Ground contact shared with U3 and J2. |
| [J14](oomp_normalized/presentation/functional_blocks.html#B95) | ESP32 enable | ESP32_EN reaches U5 alongside ground. The line also appears on J9. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B96) | Pulse output | ZED_PPS_STAT reaches U3 through R49 and also joins U1. The second pin carries 3.3V. |
| [J9](oomp_normalized/presentation/functional_blocks.html#B97) | ESP32 JTAG | MTDI, MTCK, MTMS and MTDO reach U5. Power control and radio reset share the debug lines. Check ESP32_EN. |
<!-- catalogue-blocks:end -->
