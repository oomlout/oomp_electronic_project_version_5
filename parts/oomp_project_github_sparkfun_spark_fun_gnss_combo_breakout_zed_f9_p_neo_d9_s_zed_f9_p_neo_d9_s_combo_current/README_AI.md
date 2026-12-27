<!-- oomp:reference:start -->
# ZED F9 P NEO D9 S Combo

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_gnss_combo_breakout_zed_f9_p_neo_d9_s_zed_f9_p_neo_d9_s_combo_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_gnss_combo_breakout_zed_f9_p_neo_d9_s_zed_f9_p_neo_d9_s_combo_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `55ad570fed9efc6e23d9efebe57895c37d05448c2568e2dba1ccc6271db216d5`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_gnss_dual_receiver_sparkfun` · proposed · machine · 331 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_gnss_combo_breakout_zed_f9_p_neo_d9_s_zed_f9_p_neo_d9_s_combo_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J10](oomp_normalized/presentation/functional_blocks.html#B3) | I2C access | SDA and SCL parallel the other four-contact row with 3.3V and GND. |
| [J9](oomp_normalized/presentation/functional_blocks.html#B3) | I2C access | SDA and SCL parallel the other four-contact row with 3.3V and GND. |
| [J7](oomp_normalized/presentation/functional_blocks.html#B52) | NEO serial | RXD1_NEO and TXD1_NEO plus RXD2_NEO and TXD2_NEO reach U1. Check ANT_PWR. |
| [J8](oomp_normalized/presentation/functional_blocks.html#B53) | ZED serial | RXD1_ZED and TXD1_ZED plus RXD2_ZED and TXD2_ZED reach U4. Check reset. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B54) | Receiver status | 3.3V to U1. 5V to U2. GEO to R24. GND to U1. RTK to LED2. TP to R25. TX_RDY to R26. |
<!-- catalogue-blocks:end -->
