<!-- oomp:reference:start -->
# Spark Fun Pro Driver TC78 H670 FTG

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_pro_driver_tc78_h670_ftg_spark_fun_pro_driver_tc78_h670_ftg_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_pro_driver_tc78_h670_ftg_spark_fun_pro_driver_tc78_h670_ftg_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `24789c9af92357e03c1986d8dd79d5a0b1ef024f982678332464e06d7167fdc2`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_motor_driver_stepper_sparkfun` · proposed · machine · 110 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_pro_driver_tc78_h670_ftg_spark_fun_pro_driver_tc78_h670_ftg_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J3](oomp_normalized/presentation/functional_blocks.html#B27) | Raw input | RAW reaches D1 and its bypass link. |
| [J6](oomp_normalized/presentation/functional_blocks.html#B28) | Driver settings | MODE0–3, EN, STBY and ERR accompany the VREF adjustment node. |
| [J8](oomp_normalized/presentation/functional_blocks.html#B29) | Motor outputs | OUT_A± and OUT_B± reach separate winding pairs. |
<!-- catalogue-blocks:end -->
