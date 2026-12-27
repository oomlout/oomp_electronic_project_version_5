<!-- oomp:reference:start -->
# SHTC3 Breakout Bottom Jig

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_humidity_sensor_shtc3_shtc3_breakout_bottom_jig_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_humidity_sensor_shtc3_shtc3_breakout_bottom_jig_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `dc43d4a92efb688a19f608e51f5737f7ba00967131c8effe5a984aaa35f38908`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_test_fixture_sparkfun` · partial · machine · 142 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle board has 67 layer 19 airwires and 40 multiple-contact groups but no traces, vias or zones. Recover routed fixture CAD and verify switch and probe connections.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_humidity_sensor_shtc3_shtc3_breakout_bottom_jig_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J3](oomp_normalized/presentation/functional_blocks.html#B9) | Isolated fixture pads | Only GND is shared. SCL, SDA and 3.3V are separate from TARGET_SCL, TARGET_SDA and 3.3V_POWER. |
<!-- catalogue-blocks:end -->
