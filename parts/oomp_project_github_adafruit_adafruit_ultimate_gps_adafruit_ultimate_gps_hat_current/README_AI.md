<!-- oomp:reference:start -->
# Adafruit Ultimate GPS Hat

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_ultimate_gps_adafruit_ultimate_gps_hat_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_ultimate_gps_adafruit_ultimate_gps_hat_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `d80aa3a368eb16111c0805b8c4cb760e1575e6ba2e4487e92ad8d248ca3fc2d9`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_gps_shield_uart_adafruit` · proposed · machine · 120 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_ultimate_gps_adafruit_ultimate_gps_hat_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B6) | Pi buses and GPIO | SPI clock and data, SCL/SDA, RXD/TXD and GPIO share the Pi host nets. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B7) | Digital I/O | GPIO20 and GPIO21 reach the Pi. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B8) | PPS timing | 1PPS reaches the GPS module and SJ2. |
| [RPI1](oomp_normalized/presentation/functional_blocks.html#B9) | Pi GPS serial | RXD and TXD serve the GPS module. SJ2 can connect 1PPS to GPIO4. |
<!-- catalogue-blocks:end -->
