<!-- oomp:reference:start -->
# Spark Fun Stepoko

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_stepoko_spark_fun_stepoko_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_stepoko_spark_fun_stepoko_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `83a710fdfc998b8b71a58ac118270edb512851685fb4d145dae3c57c217ab765`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_controller_cnc_sparkfun` · proposed · machine · 626 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_stepoko_spark_fun_stepoko_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP19](oomp_normalized/presentation/functional_blocks.html#B107) | Motion outputs | D2 to D4 set steps and D5 to D7 direction for the three drivers. Check STEP_ENABLE and separate VIN and 5V. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B108) | CNC controls | RXI and TXO share serial with U2. A0 to A5 include hold, restart and probe. Spindle lines share J1. Check ESTOP and supply rails. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B109) | AVR programming | MISO on D12 doubles as the Z limit. D11 MOSI and D13 SCK also control the spindle. Check RESET. |
<!-- catalogue-blocks:end -->
