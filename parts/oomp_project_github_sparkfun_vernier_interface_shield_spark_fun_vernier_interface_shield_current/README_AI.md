<!-- oomp:reference:start -->
# Spark Fun Vernier Interface Shield

[Definition](../../config/part_details/oomp_project_github_sparkfun_vernier_interface_shield_spark_fun_vernier_interface_shield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_vernier_interface_shield_spark_fun_vernier_interface_shield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `45d1672d013c9ee66244a2294fc86fa7780a4f8505101a69b673959d6e9d8c4f`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_interface_shield_analog_sparkfun` · proposed · machine · 144 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_vernier_interface_shield_spark_fun_vernier_interface_shield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B11) | Arduino multiplexer control | MUX_A0 and MUX_A1 accompany digital I/O and ground. SCL, SDA and AREF have no peers. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B16) | Host breakout | 0 and 1 reach JP2. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B17) | Digital I/O | 12 reaches S4 and 13 reaches LED1. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B18) | Power rails | Shared contacts on 5V, GND. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B19) | Sensor channels | A1/A3 reach U2, A4/A5 reach U1 and AS1_AN2 and AS2_AN2 pass directly. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B20) | Digital I/O | The D1 and D2 I/O lines accompany shared contacts 0 and 1. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B21) | Power and control | IOREF, RESET, VIN and rails reach JP1. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B22) | Sensor channels | A1/A3 reach U2, A4/A5 reach U1 and AS1_AN2 and AS2_AN2 pass directly. |
<!-- catalogue-blocks:end -->
