<!-- oomp:reference:start -->
# Spark Fun Op Amp Breakout LMV358

[Definition](../../config/part_details/oomp_project_github_sparkfun_op_amp_breakout_lmv358_spark_fun_op_amp_breakout_lmv358_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_op_amp_breakout_lmv358_spark_fun_op_amp_breakout_lmv358_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `dfe4ba0842553128a93bc302df5e439c8bab1848349a9262ac1fb9bc330faec3`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_analog_amplifier_sparkfun` · proposed · machine · 41 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_op_amp_breakout_lmv358_spark_fun_op_amp_breakout_lmv358_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B2) | Amplifier I/O | Pin 4 feeds C5. Pin 3 takes OUT from the second LMV358 stage. Pins 1 and 2 supply VCC and GND. |
<!-- catalogue-blocks:end -->
