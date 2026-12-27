<!-- oomp:reference:start -->
# Teensy 3 1 XBee Adapter

[Definition](../../config/part_details/oomp_project_github_sparkfun_teensy_3_1_xbee_adapter_teensy_3_1_xbee_adapter_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_teensy_3_1_xbee_adapter_teensy_3_1_xbee_adapter_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `5315f4bd7f7aef5975f0294bbbf268c54aaeff6299c007af5f79e7262734b9fa`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_host_shield_teensy_xbee_sparkfun` · proposed · machine · 156 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_teensy_3_1_xbee_adapter_teensy_3_1_xbee_adapter_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP4](oomp_normalized/presentation/functional_blocks.html#B8) | UART serial | Connect serial transmit and receive lines · Exposes 2, 3, 4, 5, 6, 7/RX3, 8/TX3 and more · connects to JP1 TEENSY-3.1NOSILK / S2 DPDT |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B9) | Analog signals | Measure or supply an analog signal · Exposes 3.3V, A14/DAC, GND, PROG, VBAT · connects to JP1 TEENSY-3.1NOSILK |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B10) | Ground access | Connect the common return · Exposes GND |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B11) | External radio supply | EXT_3.3V and ground provide the alternative rail for SJ4. SJ5 links that rail to VIN. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B12) | I²C access | Connect a controller to the clock and data pair · Exposes 3V, 13/SCK, A0/14, A1/15, A2/16, A3/17, A4/18/SDA0 and more · connects to JP1 TEENSY-3.1NOSILK / SJ3 D_RX |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B13) | Control and status | Use the control or status pins · Exposes DIO11, DIO12, DTR, GND, IN, OUT, RES and more · connects to JP9 CONN-09042 / S2 DPDT |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B14) | XBee digital I/O | DIO0 to DIO5, DIO9, CTS, RTS and RES2 repeat JP9 contacts. |
<!-- catalogue-blocks:end -->
