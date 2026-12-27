<!-- oomp:reference:start -->
# Spark Fun Bar Graph Breakout

[Definition](../../config/part_details/oomp_project_github_sparkfun_bar_graph_breakout_kit_spark_fun_bar_graph_breakout_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_bar_graph_breakout_kit_spark_fun_bar_graph_breakout_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `6b715e0667b00d5c3a7299fa75739accccd4bd4af49a9b7aff46128bc7ee02c9`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_display_breakout_parallel_sparkfun` · proposed · machine · 186 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_bar_graph_breakout_kit_spark_fun_bar_graph_breakout_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B9) | Serial input | SERIN goes to IC1. CLOCK, LATCH and CLEAR are common to all stages. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B10) | Spare outputs | Pins 1 and 2 carry nets 31 and 32 from IC4 QG and QH. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B11) | Serial output | SEROUT comes from IC4 QH*. CLOCK, LATCH and CLEAR pass through. |
<!-- catalogue-blocks:end -->
