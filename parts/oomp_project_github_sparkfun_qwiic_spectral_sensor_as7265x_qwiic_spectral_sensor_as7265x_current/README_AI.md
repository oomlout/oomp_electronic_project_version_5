<!-- oomp:reference:start -->
# Qwiic Spectral Sensor AS7265x

[Definition](../../config/part_details/oomp_project_github_sparkfun_qwiic_spectral_sensor_as7265x_qwiic_spectral_sensor_as7265x_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_qwiic_spectral_sensor_as7265x_qwiic_spectral_sensor_as7265x_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `bb6e5a6da27bc31038570dc9a771cdd53774f555e6ee29b5d3fb5570d4e6dd1e`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_sensor_optical_sparkfun` · proposed · machine · 138 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_qwiic_spectral_sensor_as7265x_qwiic_spectral_sensor_as7265x_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J8](oomp_normalized/presentation/functional_blocks.html#B6) | Sensor serial access | RX/SCL and TX/SDA reach U1 and J1/J4 with 3.3V and ground. For UART the source specifies closing JP2 and clearing JP1. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B6) | Sensor serial access | RX/SCL and TX/SDA reach U1 and J1/J4 with 3.3V and ground. For UART the source specifies closing JP2 and clearing JP1. Two spare pads. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B14) | Interrupt and reset | INT reaches U1. RST reaches U1 and U4 with pull-up R4. |
<!-- catalogue-blocks:end -->
