<!-- oomp:reference:start -->
# Adafruit STEMMA Reflective Photo Interrupt Sensor

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_stemma_reflective_photo_interrupt_sensor_pcb_adafruit_stemma_reflective_photo_interrupt_sensor_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_stemma_reflective_photo_interrupt_sensor_pcb_adafruit_stemma_reflective_photo_interrupt_sensor_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `0723e70927f4a7cedf5ffbe51d31e775f9634176367940c33b3d3a80b5f2ef57`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_sensor_breakout_adafruit` · proposed · machine · 36 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_stemma_reflective_photo_interrupt_sensor_pcb_adafruit_stemma_reflective_photo_interrupt_sensor_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B4) | Reflective sensor output | SIGNAL is OP1 collector with R4 to VIN and a possible LED load through SJ2. VIN and GND also reach X4. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B5) | Reflective sensor output | SIGNAL is OP1 collector with R4 to VIN and a possible LED load through SJ2. VIN and GND also reach X4. |

### Signal connections

Each row follows one net. Length covers all track segments on that net, excluding arcs, zones and via barrels.

| Contact | Signal | Direct contacts | Resistor and capacitor branches | Track mm |
|---|---|---|---|---:|
| JP1.1 | SIGNAL | JP2.1, OP1.COL, SJ2.2, X4.3 | R4 10K to VIN | 39.86 |
| JP2.1 | SIGNAL | JP1.1, OP1.COL, SJ2.2, X4.3 | R4 10K to VIN | 39.86 |
<!-- catalogue-blocks:end -->
