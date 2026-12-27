<!-- oomp:reference:start -->
# ACS712 30A

[Definition](../../config/part_details/oomp_project_github_soldered_electronics_current_sensor_30_a_acs712_breakout_hardware_design_sensor_current_acs712_30a_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_soldered_electronics_current_sensor_30_a_acs712_breakout_hardware_design_sensor_current_acs712_30a_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `1c73c57ace9b42cdc1c7e6f101e6d7904a2f2c257c5b09496ff191b4f664f79b`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_sensor_breakout_analog_soldered_electronics` · proposed · machine · 56 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_soldered_electronics_current_sensor_30_a_acs712_breakout_hardware_design_sensor_current_acs712_30a_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [K2](oomp_normalized/presentation/functional_blocks.html#B4) | Current signal and reference | OUT taps U2 and selectable feedback through K3. VREF comes from U3 and biases U2. GND and VCC complete the header. |

### Signal connections

Each row follows one net. Length covers all track segments on that net, excluding arcs, zones and via barrels.

| Contact | Signal | Direct contacts | Resistor and capacitor branches | Track mm |
|---|---|---|---|---:|
| K2.2 | OUT | K3.1, K3.3, K3.5, U2.1 (OUT) | — | 28.97 |
| K2.3 | VREF | U2.3 (IN+), U3.1 (OUT), U3.4 (IN-) | — | 36.06 |
<!-- catalogue-blocks:end -->
