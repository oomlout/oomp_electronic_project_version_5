<!-- oomp:reference:start -->
# Spark Fun Pressure Breakout MPL115 A1

[Definition](../../config/part_details/oomp_project_github_sparkfun_barometric_pressure_sensor_breakout_mpl115_a1_spark_fun_pressure_breakout_mpl115_a1_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_barometric_pressure_sensor_breakout_mpl115_a1_spark_fun_pressure_breakout_mpl115_a1_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `b6cf21d99c35f5f7d8c293e0b45eed68f034df31f15cf178ebcce93a3a6ae25b`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_sensor_breakout_sparkfun` · proposed · machine · 19 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_barometric_pressure_sensor_breakout_mpl115_a1_spark_fun_pressure_breakout_mpl115_a1_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B2) | Pressure SPI and shutdown | Pins 1–7 carry SHDN, CSN, DOUT, DIN, SCLK, GND and VDD. CSN, DOUT and DIN use U1 pins 5–7. |

### Signal connections

Each row follows one net. Length covers all track segments on that net, excluding arcs, zones and via barrels.

| Contact | Signal | Direct contacts | Resistor and capacitor branches | Track mm |
|---|---|---|---|---:|
| JP1.2 | CSN | U1.5 (RST/CS) | — | 7.75 |
| JP1.4 | DIN | U1.7 (SDA/DIN) | — | 6.68 |
| JP1.3 | DOUT | U1.6 (NC/DOUT) | — | 7.21 |
| JP1.5 | SCLK | U1.8 (SCLK) | — | 6.70 |
| JP1.1 | SHDN | U1.4 (SHDN) | — | 12.37 |
<!-- catalogue-blocks:end -->
