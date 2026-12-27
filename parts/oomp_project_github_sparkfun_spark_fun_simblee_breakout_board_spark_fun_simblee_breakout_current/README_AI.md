<!-- oomp:reference:start -->
# Spark Fun Simblee Breakout

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_simblee_breakout_board_spark_fun_simblee_breakout_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_simblee_breakout_board_spark_fun_simblee_breakout_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `b653788bcdbd9ebf4d74caea6b450cdf35c436183a3e135e7bb7ac0fdf547885`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_interface_bluetooth_sparkfun` · proposed · machine · 113 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_simblee_breakout_board_spark_fun_simblee_breakout_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B6) | Serial program | DTR couples to reset. RXI uses R2 and TXO goes to U2. VIN feeds U1. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B7) | Module I/O | AIN3 through AIN7 and GPIO reach U2. D2 and S2 share the first two analog pins. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B8) | Radio control | RXI_PROTECTED, TXO, RESET and FACTORY reach U2 with GPIO contacts and 3.3V. |
<!-- catalogue-blocks:end -->
