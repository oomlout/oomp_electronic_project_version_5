<!-- oomp:reference:start -->
# HX711 Load Cell

[Definition](../../config/part_details/oomp_project_github_soldered_electronics_load_cell_ampfilier_hx711_board_hardware_design_sensor_load_cell_hx711_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_soldered_electronics_load_cell_ampfilier_hx711_board_hardware_design_sensor_load_cell_hx711_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `fe3b35d258d2be5705fb5346c66bc67851e98e5d6e1fc12b1667cf819830081a`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_sensor_breakout_soldered_electronics` · proposed · machine · 52 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_soldered_electronics_load_cell_ampfilier_hx711_board_hardware_design_sensor_load_cell_hx711_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [K2](oomp_normalized/presentation/functional_blocks.html#B5) | Load cell channel B | Pins 1 and 2 connect directly to HX711 INNB- and INPB+ respectively. |
| [K3](oomp_normalized/presentation/functional_blocks.html#B6) | HX711 clock and data | Pins 1 and 2 reach HX711 PD_SCK and DOUT. Pins 3 and 4 carry VCC and GND. This pair alone does not establish SPI. |
| [K1](oomp_normalized/presentation/functional_blocks.html#B7) | Load cell channel A | Pins 2 and 3 feed HX711 INPA+ and INNA- through R2 and R1. Pin 5 receives filtered excitation via R5. Pins 1 and 4 are grounded. |

### Signal connections

Each row follows one net. Length covers all track segments on that net, excluding arcs, zones and via barrels.

| Contact | Signal | Direct contacts | Resistor and capacitor branches | Track mm |
|---|---|---|---|---:|
| K2.1 | Net-(U1-INNB-) | U1.9 (INNB-) | — | 16.70 |
| K2.2 | Net-(U1-INPB+) | U1.10 (INPB+) | — | 18.83 |
| K3.2 | Net-(U1-DOUT) | U1.12 (DOUT) | — | 6.32 |
| K3.1 | Net-(U1-PD_SCK) | U1.11 (PD_SCK) | — | 6.75 |
| K1.5 | Net-(C1-Pad2) | — | C1 100nF to GND, C2 10uF to GND, R5 10R to Net-(Q1-C) | 9.06 |
| K1.2 | Net-(K1-Pad2) | — | R2 100R to Net-(U1-INPA+) | 12.45 |
| K1.3 | Net-(K1-Pad3) | — | R1 100R to Net-(U1-INNA-) | 14.41 |
<!-- catalogue-blocks:end -->
