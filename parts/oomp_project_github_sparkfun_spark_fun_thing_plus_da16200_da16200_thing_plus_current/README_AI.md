<!-- oomp:reference:start -->
# DA16200 Thing Plus

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_thing_plus_da16200_da16200_thing_plus_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_thing_plus_da16200_da16200_thing_plus_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `739e7dfcd5e5d6be1e48d24c80fe999a9e7c0ed22786650fcfa16d39a06d86ba`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_wireless_sparkfun` · proposed · machine · 218 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_thing_plus_da16200_da16200_thing_plus_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J7](oomp_normalized/presentation/functional_blocks.html#B35) | Debug contacts | TCLK and TMS are named. TDI, TDO and reset positions land on GPIOC8, GPIOC7 and GPIOC6. Check their functions. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B36) | Thing Plus | I²C, U1RXI and U1TXO, A_CH2 and A_CH3 and SPI PICO, POCI and CSB. Check RESET/SPI_CLK. A0 to A3 are open. |
<!-- catalogue-blocks:end -->
