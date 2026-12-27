<!-- oomp:reference:start -->
# Spark Fun 6 Do F LSM6 DSO

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_qwiic_6_do_f_lsm6_dso_spark_fun_6_do_f_lsm6_dso_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_qwiic_6_do_f_lsm6_dso_spark_fun_6_do_f_lsm6_dso_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `48d9385f377689d4ee1b98ab95a500c06eedea78a0ea462881c6ec7b285e2918`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_sensor_breakout_i2c_sparkfun` · partial · machine · 64 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

LSM6DS0 and LSM6DSO differ in final character.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_qwiic_6_do_f_lsm6_dso_spark_fun_6_do_f_lsm6_dso_current/functional_blocks.html

### Component corrections

The original BOM is preserved. Use these corrections when selecting parts.

- L1 — The design specifies 30 ohm. The 600 ohm match conflicts.
<!-- catalogue-blocks:end -->
