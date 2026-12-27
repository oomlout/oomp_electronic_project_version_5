<!-- oomp:reference:start -->
# Spark Fun Thermocouple Breakout

[Definition](../../config/part_details/oomp_project_github_sparkfun_max31855_k_thermocouple_breakout_spark_fun_thermocouple_breakout_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_max31855_k_thermocouple_breakout_spark_fun_thermocouple_breakout_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `0a98d5f8d7bb29f0ddda249a251e00b66e1ce978b834c70670887fd0bb1fc8c6`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_sensor_breakout_sparkfun` · proposed · machine · 29 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_max31855_k_thermocouple_breakout_spark_fun_thermocouple_breakout_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B2) | Thermocouple SPI, DNP | DNP header. Pins 1–4 carry GND, VCC, SCK and U1 serial output. Pin 5 is open. Pin 6 is CS with R1 to VCC. |

### Signal connections

Each row follows one net. Length covers all track segments on that net, excluding arcs, zones and via barrels.

| Contact | Signal | Direct contacts | Resistor and capacitor branches | Track mm |
|---|---|---|---|---:|
| JP1.4 | Net-(U1-(MI)SO) | U1.7 ((MI)SO) | — | 6.28 |
| JP1.3 | Net-(U1-SCK) | U1.5 (SCK) | — | 6.28 |
| JP1.6 | Net-(U1-~{CS}) | U1.6 (~{CS}) | R1 10K to VCC | 19.19 |
<!-- catalogue-blocks:end -->
