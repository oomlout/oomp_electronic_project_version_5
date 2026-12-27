<!-- oomp:reference:start -->
# Spark Fun Azure Wave Module Thing Plus AW CU488

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_thing_plus_aw_cu488_spark_fun_azure_wave_module_thing_plus_aw_cu488_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_thing_plus_aw_cu488_spark_fun_azure_wave_module_thing_plus_aw_cu488_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `1461d0a4db8f5928efc9373d61920bbd29cc006ab0b746f22965dfeeab3fca6f`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_thing_plus_sparkfun` · proposed · machine · 312 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_thing_plus_aw_cu488_spark_fun_azure_wave_module_thing_plus_aw_cu488_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J6](oomp_normalized/presentation/functional_blocks.html#B30) | Log serial | PA7/UART-LOG-TXD and PA8/UART-LOG-RXD reach U1 with PA0, PA2 and PA4. |
| [J7](oomp_normalized/presentation/functional_blocks.html#B31) | Port A | PA14, PA15, PA27 and PA28 reach U1 with ground. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B32) | Thing Plus | PA16 to PA19 carry SPI, PA25 and PA26 share I²C with J3. LP_UART_RXD and LP_UART_TXD accompany A0 to A6 and GPIO. |
<!-- catalogue-blocks:end -->
