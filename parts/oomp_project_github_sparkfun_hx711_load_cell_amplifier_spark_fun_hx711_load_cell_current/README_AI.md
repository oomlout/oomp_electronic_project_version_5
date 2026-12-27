<!-- oomp:reference:start -->
# Spark Fun HX711 Load Cell

[Definition](../../config/part_details/oomp_project_github_sparkfun_hx711_load_cell_amplifier_spark_fun_hx711_load_cell_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_hx711_load_cell_amplifier_spark_fun_hx711_load_cell_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `2a99ef5f8b7932c103064ad89119dfd8cb6b3c98097d34cdbac84e1b78e912fc`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_sensor_breakout_sparkfun` · proposed · machine · 59 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_hx711_load_cell_amplifier_spark_fun_hx711_load_cell_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B5) | Bridge channel B | B+ and B- reach INB+ and INB- directly without the A channel RC filter. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B6) | HX711 data and clock | DAT and SCK connect to DOUT and PD_SCK. VDD and VCC feed separate digital and analog supply pins. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B7) | Bridge A and excitation | A+ and A- reach INA± via R4/R3. Pin 5 supplies AVDD after L1. Pins 1 and 4 are ground. |
<!-- catalogue-blocks:end -->
