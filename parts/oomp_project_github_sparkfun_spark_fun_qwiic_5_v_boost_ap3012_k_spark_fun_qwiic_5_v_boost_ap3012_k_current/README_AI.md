<!-- oomp:reference:start -->
# SparkFun Qwiic 5V Boost - AP3012K

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_qwiic_5_v_boost_ap3012_k_spark_fun_qwiic_5_v_boost_ap3012_k_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_qwiic_5_v_boost_ap3012_k_spark_fun_qwiic_5_v_boost_ap3012_k_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `864a345f6bf4286158e0f5297401e4d129e78d3cc1f9e04a732ccd51496cbf85`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_power_converter_boost_sparkfun` · proposed · machine · 68 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_qwiic_5_v_boost_ap3012_k_spark_fun_qwiic_5_v_boost_ap3012_k_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J3](oomp_normalized/presentation/functional_blocks.html#B9) | I²C and control | HV_SCL and HV_SDA reach the translated bus alongside SHDN and both rails. |
<!-- catalogue-blocks:end -->
