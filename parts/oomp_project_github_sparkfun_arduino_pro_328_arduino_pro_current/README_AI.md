<!-- oomp:reference:start -->
# Arduino Pro

[Definition](../../config/part_details/oomp_project_github_sparkfun_arduino_pro_328_arduino_pro_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_arduino_pro_328_arduino_pro_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `62d9eff8bc1667cc09b0017e14955ce94ccf68bd7f14169574fc4d140faafd7e`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_avr_sparkfun` · proposed · machine · 128 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_arduino_pro_328_arduino_pro_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J2](oomp_normalized/presentation/functional_blocks.html#B12) | Analog inputs | All six analog lines from channel 0 through channel 5 reach the AVR. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B13) | GPIO and UART | RX-IP and TX-OP reach the AVR side of R1 and R3 beside D2 to D7. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B14) | Battery contacts | LIPO and ground repeat the JP1 battery connection upstream of S1. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B15) | Power rails | Exposes GND, RAW |
| [J3](oomp_normalized/presentation/functional_blocks.html#B16) | SPI access | Access the synchronous serial bus · Exposes AREF, D8, D9, D10, GND, MISO, MOSI and more · connects to U1 ATMEGA328 / JP3 ISP |
| [J4](oomp_normalized/presentation/functional_blocks.html#B17) | Control and status | Use the control or status pins · Exposes GND, RESET, VCC, VIN · connects to S2 Reset / C2 0.1uF |
<!-- catalogue-blocks:end -->
