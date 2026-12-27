<!-- oomp:reference:start -->
# RFD77402 To F Sensor

[Definition](../../config/part_details/oomp_project_github_sparkfun_qwiic_distance_rfd77402_rfd77402_to_f_sensor_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_qwiic_distance_rfd77402_rfd77402_to_f_sensor_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `d088b683295a491e4c30b6e2d5f615f615a0380038fab5b416b9def0e1fe10d2`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_sensor_breakout_i2c_sparkfun` · proposed · machine · 31 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_qwiic_distance_rfd77402_rfd77402_to_f_sensor_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J4](oomp_normalized/presentation/functional_blocks.html#B3) | I2C breakout | Pins 1 to 4 carry GND, +3V3, SDA and SCL. U1 pins 6 and 5 share the bus with both Qwiic connectors. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B5) | Sensor interrupt | J3 pin 1 exposes the ~INT net from U1 pin 1. |
<!-- catalogue-blocks:end -->
