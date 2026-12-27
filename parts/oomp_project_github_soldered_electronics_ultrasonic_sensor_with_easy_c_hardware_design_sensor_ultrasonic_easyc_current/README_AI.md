<!-- oomp:reference:start -->
# Ultrasonic Sensor easyC

[Definition](../../config/part_details/oomp_project_github_soldered_electronics_ultrasonic_sensor_with_easy_c_hardware_design_sensor_ultrasonic_easyc_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_soldered_electronics_ultrasonic_sensor_with_easy_c_hardware_design_sensor_ultrasonic_easyc_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `89e2a757d25279ed9ababa1ec6e54a0c613b340835aae8623e465bbaf78aaeee`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_sensor_interface_ultrasonic_soldered_electronics` · proposed · machine · 56 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_soldered_electronics_ultrasonic_sensor_with_easy_c_hardware_design_sensor_ultrasonic_easyc_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [K1](oomp_normalized/presentation/functional_blocks.html#B6) | Ultrasonic sensor | TRIG and ECHO reach PA5 and PA4. The header provides 5V and ground. Signal compatibility is unverified. |
| [K3](oomp_normalized/presentation/functional_blocks.html#B7) | UPDI programming | Exposes 3V3, GND, UPDI · connects to U1 ATTINY404-SSNR |
<!-- catalogue-blocks:end -->
