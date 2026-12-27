<!-- oomp:reference:start -->
# Open Segment

[Definition](../../config/part_details/oomp_project_github_sparkfun_open_segment_open_segment_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_open_segment_open_segment_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `df4d0e1f72ae394a8f52fbefbf72d51cd40121c62f4124a0a3247dc745a17c3c`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_display_controller_seven_segment_sparkfun` · proposed · machine · 151 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_open_segment_open_segment_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B11) | I2C, SPI and UART | Access SDA/SCL, SCK/SDI/SDO and RXI/TXO alongside RAW, ground and slave select. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B12) | A7 analog access | A7 reaches the corresponding AVR analog channel. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B13) | Power rails | Exposes GND, RAW |
| [JP13](oomp_normalized/presentation/functional_blocks.html#B14) | I²C access | Connect a controller to the clock and data pair · Exposes SCL, SDA · connects to U2 ATMEGA328 |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B15) | A6 analog access | A6 reaches the corresponding AVR analog channel. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B16) | Control and status | Use the control or status pins · Exposes RST · connects to C3 0.1uF / R1 10k |
<!-- catalogue-blocks:end -->
