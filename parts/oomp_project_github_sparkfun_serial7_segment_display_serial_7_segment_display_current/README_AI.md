<!-- oomp:reference:start -->
# Serial 7 Segment Display

[Definition](../../config/part_details/oomp_project_github_sparkfun_serial7_segment_display_serial_7_segment_display_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_serial7_segment_display_serial_7_segment_display_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `5f4906516d83ca82b6a4fadf5371b99187d7dee75817bf82966a3b0aca9147be`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_display_breakout_serial_sparkfun` · proposed · machine · 95 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_serial7_segment_display_serial_7_segment_display_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B5) | I²C access | Connect a controller to the clock and data pair · Exposes SCL, SDA · connects to ATMEGA328P-AU0 ATMEGA328P-AU |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B6) | Power rails | Exposes GND, VCC |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B7) | I²C access | Connect a controller to the clock and data pair · Exposes SCL, SDA · connects to ATMEGA328P-AU0 ATMEGA328P-AU |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B8) | Power rails | Exposes GND, VCC |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B9) | SPI access | Access the synchronous serial bus · Exposes ADC6, ADC7, GND, MISO, MOSI, RESET, RX and more · connects to ATMEGA328P-AU0 ATMEGA328P-AU / C3 0.1uF |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B10) | UART serial | Connect serial transmit and receive lines · Exposes GND, RX, TX, VCC · connects to ATMEGA328P-AU0 ATMEGA328P-AU / C3 0.1uF |
<!-- catalogue-blocks:end -->
