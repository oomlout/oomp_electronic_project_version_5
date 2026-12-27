<!-- oomp:reference:start -->
# Adafruit Capacitive Touch HAT

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_capacitive_touch_hat_pcb_adafruit_capacitive_touch_hat_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_capacitive_touch_hat_pcb_adafruit_capacitive_touch_hat_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `e8399fe0eb5d8a27ca711bf1d4f58c826a9daac96733f657ade0372d3d2d9376`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_touch_shield_i2c_adafruit` · proposed · machine · 156 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_capacitive_touch_hat_pcb_adafruit_capacitive_touch_hat_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [ADDR0](oomp_normalized/presentation/functional_blocks.html#B19) | Control contacts | ADDR reaches U2 and R6. |
| [IRQ0](oomp_normalized/presentation/functional_blocks.html#B20) | Control contacts | IRQ reaches U2 and the indicator branch. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B21) | Touch electrode | ELEC11 reaches U2 and the matching clip. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B22) | Touch electrode | ELEC2 reaches U2 and the matching clip. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B23) | Touch electrode | ELEC1 reaches U2 and the matching clip. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B24) | Touch electrode | ELEC0 reaches U2 and the matching clip. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B25) | Touch electrode | ELEC10 reaches U2 and the matching clip. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B26) | Touch electrode | ELEC9 reaches U2 and the matching clip. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B27) | Touch electrode | ELEC8 reaches U2 and the matching clip. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B28) | Touch electrode | ELEC7 reaches U2 and the matching clip. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B29) | Touch electrode | ELEC6 reaches U2 and the matching clip. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B30) | Touch electrode | ELEC5 reaches U2 and the matching clip. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B31) | Touch electrode | ELEC4 reaches U2 and the matching clip. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B32) | Touch electrode | ELEC3 reaches U2 and the matching clip. |
| [UNK#26](oomp_normalized/presentation/functional_blocks.html#B33) | Digital I/O | GPIO26 reaches the selectable IRQ path through SJ2. |
| [CONN1](oomp_normalized/presentation/functional_blocks.html#B34) | Pi buses and GPIO | SPI clock and data, SCL/SDA, RXD/TXD and GPIO share the Pi host nets. |
| [RPI1](oomp_normalized/presentation/functional_blocks.html#B35) | Pi touch controller | SCL and SDA serve the touch interface alongside GPIO, supply rails and ground. |
<!-- catalogue-blocks:end -->
