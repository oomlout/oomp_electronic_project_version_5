<!-- oomp:reference:start -->
# Qwiic Shield for Arduino

[Definition](../../config/part_details/oomp_project_github_sparkfun_qwiic_shield_for_arduino_qwiic_shield_for_arduino_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_qwiic_shield_for_arduino_qwiic_shield_for_arduino_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `561faa696ea2b0d764146bdd722ffe58a584a1153d0fdda449b5051510e96757`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_interface_shield_i2c_sparkfun` · proposed · machine · 95 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_qwiic_shield_for_arduino_qwiic_shield_for_arduino_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U1](oomp_normalized/presentation/functional_blocks.html#B7) | Arduino peripheral I/O | SCL_R3 and SDA_R3 share the rows with RX, TX, digital pins and IOREF. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B8) | Host bus row | SCL_R3 and SDA_R3 share the Arduino breakout rows with host I/O. |
| [J6](oomp_normalized/presentation/functional_blocks.html#B9) | Power and control | IOREF, VIN, reset and supply contacts reach U1. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B10) | Serial and GPIO | RX/TX share D2–7 on the Arduino row. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B11) | Host bus row | SCL_R3 and SDA_R3 share the Arduino breakout rows with host I/O. |
<!-- catalogue-blocks:end -->
