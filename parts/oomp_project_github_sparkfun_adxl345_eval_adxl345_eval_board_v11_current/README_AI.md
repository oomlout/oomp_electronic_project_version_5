<!-- oomp:reference:start -->
# ADXL345 Eval Board v11

[Definition](../../config/part_details/oomp_project_github_sparkfun_adxl345_eval_adxl345_eval_board_v11_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_adxl345_eval_adxl345_eval_board_v11_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `06bd5d219e4128a48eb353e80c293b9dd76c50cf41f5b0123e3cc87d04fbd5c3`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_sensor_evaluation_accelerometer_sparkfun` · partial · machine · 155 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Binary Eagle source. Exported schematic and copper only, original terminal groups unverified. | Binary Eagle. Recheck the original schematic and board terminal groups.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_adxl345_eval_adxl345_eval_board_v11_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B17) | Power rails | Exposes GND, RAW |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B18) | UART serial | Connect serial transmit and receive lines · Exposes GND, RX-I, TX-O, VCC · connects to IC1 FT232RLSSOP / U1 ATMEGA168 |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B19) | Digital I/O | Connect external digital inputs or outputs · Exposes GND, PB0, PB1, PC4, PC5, PC6, PC7 and more · connects to U1 ATMEGA168 |
<!-- catalogue-blocks:end -->
