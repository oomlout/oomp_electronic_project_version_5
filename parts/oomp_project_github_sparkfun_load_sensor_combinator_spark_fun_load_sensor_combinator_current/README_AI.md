<!-- oomp:reference:start -->
# Spark Fun Load Sensor Combinator

[Definition](../../config/part_details/oomp_project_github_sparkfun_load_sensor_combinator_spark_fun_load_sensor_combinator_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_load_sensor_combinator_spark_fun_load_sensor_combinator_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `7d28ea428abc0bad6be0f64e20043e1679d77313ef3a6a1d0fb6049c33520b5a`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_passive_adapter_sparkfun` · proposed · machine · 28 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_load_sensor_combinator_spark_fun_load_sensor_combinator_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B1) | Lower left bridge corner | Pins 1/2 pair with JP1.1 and JP4.2. Pin 3 takes A+ to JP5 and JP6. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B2) | Lower right bridge corner | Pins 1/2 pair with JP2.1 and JP3.2. Pin 3 takes E+ to JP5 and JP6. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B3) | Temperature connection | GND, TEMP_DAT and 5V run to JP6 pins 1–3. No local temperature device is shown. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B4) | Bridge excitation and signal | Pins 1–4 carry E+, E−, A− and A+ to JP6 and the corner headers. Pin 5 is open. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B5) | Upper left bridge corner | Pins 1/2 pair with JP3.1 and JP2.2. Pin 3 takes E− to JP5 and JP6. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B6) | Upper right bridge corner | Pins 1/2 pair with JP4.1 and JP1.2. Pin 3 takes A− to JP5 and JP6. |

### Signal connections

Each row follows one net. Length covers all track segments on that net, excluding arcs, zones and via barrels.

| Contact | Signal | Direct contacts | Resistor and capacitor branches | Track mm |
|---|---|---|---|---:|
| JP3.3 | A+ | JP5.4, JP6.5 | — | 44.28 |
| JP3.1 | Net-(JP1-Pad1) | JP1.1 | — | 13.75 |
| JP3.2 | Net-(JP3-Pad2) | JP4.2 | — | 5.08 |
| JP4.3 | E+ | JP5.1, JP6.8 | — | 35.02 |
| JP4.1 | Net-(JP2-Pad1) | JP2.1 | — | 13.75 |
| JP4.2 | Net-(JP3-Pad2) | JP3.2 | — | 5.08 |
| JP7.2 | TEMP_DAT | JP6.2 | — | 10.05 |
| JP5.4 | A+ | JP3.3, JP6.5 | — | 44.28 |
| JP5.3 | A- | JP2.3, JP6.4 | — | 22.47 |
| JP5.1 | E+ | JP4.3, JP6.8 | — | 35.02 |
| JP5.2 | E- | JP1.3, JP6.7 | — | 42.26 |
| JP1.3 | E- | JP5.2, JP6.7 | — | 42.26 |
| JP1.1 | Net-(JP1-Pad1) | JP3.1 | — | 13.75 |
| JP1.2 | Net-(JP1-Pad2) | JP2.2 | — | 5.08 |
| JP2.3 | A- | JP5.3, JP6.4 | — | 22.47 |
| JP2.2 | Net-(JP1-Pad2) | JP1.2 | — | 5.08 |
| JP2.1 | Net-(JP2-Pad1) | JP4.1 | — | 13.75 |
<!-- catalogue-blocks:end -->
