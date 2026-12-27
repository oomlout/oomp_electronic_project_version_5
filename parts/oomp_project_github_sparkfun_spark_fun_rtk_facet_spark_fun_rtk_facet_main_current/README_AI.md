<!-- oomp:reference:start -->
# Spark Fun RTK Facet Main

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_rtk_facet_spark_fun_rtk_facet_main_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_rtk_facet_spark_fun_rtk_facet_main_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `636e2093324e0ca91e9d35b67ccbc772b2d44c7780b453df2e200013cbeb520d`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_gnss_rtk_sparkfun` · proposed · machine · 470 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_rtk_facet_spark_fun_rtk_facet_main_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J3](oomp_normalized/presentation/functional_blocks.html#B81) | Receiver return | Ground contact shared with U3 and J2. |
| [J14](oomp_normalized/presentation/functional_blocks.html#B82) | ESP32 enable | ESP32_EN reaches U5 alongside ground. The line also appears on J9. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B83) | Pulse output | ZED_PPS_STAT reaches U3 through R41 and also joins U1. The second pin carries 3.3V. |
| [J9](oomp_normalized/presentation/functional_blocks.html#B84) | ESP32 JTAG | MTDI, MTCK, MTMS and MTDO reach U5. Power control and radio reset share the debug lines. Check ESP32_EN. |
<!-- catalogue-blocks:end -->
