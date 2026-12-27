<!-- oomp:reference:start -->
# PMS7003 Adapter

[Definition](../../config/part_details/oomp_project_github_soldered_electronics_pms7003_sensor_adapter_hardware_design_sensor_pms7003_adapter_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_soldered_electronics_pms7003_sensor_adapter_hardware_design_sensor_pms7003_adapter_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `27f9be8dcfdfc7564b15488ee1950ef5017aed7419629c55aa0a335c33af4367`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_sensor_adapter_uart_soldered_electronics` · proposed · machine · 29 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_soldered_electronics_pms7003_sensor_adapter_hardware_design_sensor_pms7003_adapter_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [K2](oomp_normalized/presentation/functional_blocks.html#B2) | PMS7003 sensor interface | SET, RESET, TX and RX share K1 nets. Pins 1 and 10 receive the 5V boost rail, 2 and 9 return to GND and 3 and 4 are unassigned. |
| [K1](oomp_normalized/presentation/functional_blocks.html#B3) | PMS7003 host interface | SET, RESET, TX and RX connect directly to K2. VCC feeds L1 and the boost circuit. GND is shared. |

### Signal connections

Each row follows one net. Length covers all track segments on that net, excluding arcs, zones and via barrels.

| Contact | Signal | Direct contacts | Resistor and capacitor branches | Track mm |
|---|---|---|---|---:|
| K2.1 | 5V | U1.4 (VOUT) | C1 CL10A226MPCNUBE to GND, C2 CL10A226MPCNUBE to GND | 16.17 |
| K2.10 | 5V | U1.4 (VOUT) | C1 CL10A226MPCNUBE to GND, C2 CL10A226MPCNUBE to GND | 16.17 |
| K2.8 | RESET | K1.2 | — | 16.40 |
| K2.7 | RX | K1.4 | — | 14.41 |
| K2.5 | SET | K1.1 | — | 20.11 |
| K2.6 | TX | K1.3 | — | 14.28 |
| K1.2 | RESET | K2.8 | — | 16.40 |
| K1.4 | RX | K2.7 | — | 14.41 |
| K1.1 | SET | K2.5 | — | 20.11 |
| K1.3 | TX | K2.6 | — | 14.28 |
<!-- catalogue-blocks:end -->
