<!-- oomp:reference:start -->
# Spark Fun Open PIR NCS36000

[Definition](../../config/part_details/oomp_project_github_sparkfun_open_pir_spark_fun_open_pir_ncs36000_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_open_pir_spark_fun_open_pir_ncs36000_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `12f8f02a86b1cacce7cf785566538e0c76d6a842d95081e61fcbb42f84d024f0`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_sensor_breakout_analog_sparkfun` · proposed · machine · 66 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_open_pir_spark_fun_open_pir_ncs36000_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J8](oomp_normalized/presentation/functional_blocks.html#B7) | PIR analog and motion outputs | A_OUT reaches U1 OP2_O and OUT reaches the separate motion output. J2 repeats both signals, VCC and GND. |

### Signal connections

Each row follows one net. Length covers all track segments on that net, excluding arcs, zones and via barrels.

| Contact | Signal | Direct contacts | Resistor and capacitor branches | Track mm |
|---|---|---|---|---:|
| J8.1 | A_OUT | J2.1, R4.1 (CCW), U1.1 (OP2_O) | C4 10nF to Net-(R4-CW) | 40.61 |
| J8.4 | OUT | J2.4, U1.8 (OUT) | — | 14.40 |
<!-- catalogue-blocks:end -->
