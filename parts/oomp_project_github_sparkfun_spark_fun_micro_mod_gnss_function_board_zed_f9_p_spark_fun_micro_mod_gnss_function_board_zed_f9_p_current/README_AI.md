<!-- oomp:reference:start -->
# Spark Fun Micro Mod GNSS Function Board ZED F9 P

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_micro_mod_gnss_function_board_zed_f9_p_spark_fun_micro_mod_gnss_function_board_zed_f9_p_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_micro_mod_gnss_function_board_zed_f9_p_spark_fun_micro_mod_gnss_function_board_zed_f9_p_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `77b92c5eacaade0b7f5ae5a44ffd118ef224890778f1494f1e351c28234ff434`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_gnss_function_card_sparkfun` · proposed · machine · 380 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_micro_mod_gnss_function_board_zed_f9_p_spark_fun_micro_mod_gnss_function_board_zed_f9_p_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J10](oomp_normalized/presentation/functional_blocks.html#B53) | RTCM serial | GND to U1. RX2/RTCM to U7. TX2/RTCM to U7. |
| [J6](oomp_normalized/presentation/functional_blocks.html#B54) | Backup rail | V_BATT to U8. |
| [J11](oomp_normalized/presentation/functional_blocks.html#B55) | Safe boot | ZED_~{SAFEBOOT} to U8. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B56) | ZED supply | V_ZED to U1. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B57) | Ground access | GND to U1. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B58) | Ground access | GND to U1. |
| [J7](oomp_normalized/presentation/functional_blocks.html#B59) | Ground access | GND to U1. |
| [J8](oomp_normalized/presentation/functional_blocks.html#B60) | Ground access | GND to U1. |
| [J12](oomp_normalized/presentation/functional_blocks.html#B61) | Reset | GND to U1. ~{RESET} to U7. |
| [J13](oomp_normalized/presentation/functional_blocks.html#B62) | External IRQ | EXTINT to U7. GND to U1. |
| [J14](oomp_normalized/presentation/functional_blocks.html#B63) | PPS pair | U9 converts PPS to PPS_DIFF_P and PPS_DIFF_N with adjacent ground contacts. |
<!-- catalogue-blocks:end -->
