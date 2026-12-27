<!-- oomp:reference:start -->
# Adafruit RGB Matrix HAT

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_rgb_matrix_hat_pcb_adafruit_rgb_matrix_hat_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_rgb_matrix_hat_pcb_adafruit_rgb_matrix_hat_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `f511b5816c1678460e0a809750acacc9fa7a8356c53ae3eb856b70aa0161735b`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_display_shield_matrix_adafruit` · proposed · machine · 195 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_rgb_matrix_hat_pcb_adafruit_rgb_matrix_hat_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [CONN1](oomp_normalized/presentation/functional_blocks.html#B8) | Pi buses and GPIO | SPI clock and data, SCL/SDA, RXD/TXD and GPIO share the Pi host nets. |
| [JP15](oomp_normalized/presentation/functional_blocks.html#B9) | RGB matrix | Data and address lines share CLK and LAT. Check the E selection link. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B10) | Digital I/O | GPIO24 reaches the Pi row. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B11) | Digital I/O | GPIO13 reaches the Pi row. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B12) | Digital I/O | GPIO16 reaches the Pi row. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B13) | Digital I/O | GPIO26 reaches the Pi row. |
| [JP13](oomp_normalized/presentation/functional_blocks.html#B14) | Digital I/O | GPIO20 reaches the Pi row. |
| [JP14](oomp_normalized/presentation/functional_blocks.html#B15) | Digital I/O | GPIO21 reaches the Pi row. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B16) | Digital I/O | GPIO4 reaches the Pi row. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B17) | Digital I/O | GPIO17 reaches the Pi row. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B18) | Digital I/O | GPIO27 reaches the Pi row. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B19) | Digital I/O | GPIO22 reaches the Pi row. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B20) | Digital I/O | GPIO23 reaches the Pi row. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B21) | Digital I/O | GPIO5 reaches the Pi row. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B22) | Digital I/O | GPIO6 reaches the Pi row. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B23) | Digital I/O | GPIO12 reaches the Pi row. |
| [RPI1](oomp_normalized/presentation/functional_blocks.html#B24) | Pi matrix display I/O | Pi GPIO positions feed the matrix control and parallel data paths alongside power and ground. |
<!-- catalogue-blocks:end -->
