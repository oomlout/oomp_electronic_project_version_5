<!-- oomp:reference:start -->
# Sparkfun Mi P Pro Mini Pack

[Definition](../../config/part_details/oomp_project_github_sparkfun_mi_p_pro_mini_pack_sparkfun_mi_p_pro_mini_pack_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_mi_p_pro_mini_pack_sparkfun_mi_p_pro_mini_pack_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `b82898106fbf10b77dd361b3391ab2c37f15903e70650d3743bf76d72f2cf84f`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_avr_sparkfun` · proposed · machine · 179 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_mi_p_pro_mini_pack_sparkfun_mi_p_pro_mini_pack_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP10](oomp_normalized/presentation/functional_blocks.html#B15) | Control and status | Use the control or status pins · Exposes SELECT · connects to R5 10K / SJ5 D2 Jumper |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B16) | A4 and A5 | These two analog pins also support the I2C pair. Both have a resistor to VCC. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B17) | Additional analog inputs | A6 and A7 extend the A0 to A3 row on JP6. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B18) | Ground access | Connect the common return · Exposes GND |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B19) | Ground access | Connect the common return · Exposes GND |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B20) | Selectable power rows | Pins 1 to 4 connect to SJ4 and pins 5 to 8 to SJ2. Both groups have VIN and VCC options. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B21) | Selectable power rows | Pins 1 to 4 connect to SJ3 and pins 5 to 8 to SJ1. Both groups have VIN and VCC options. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B22) | SPI access | Access the synchronous serial bus · Exposes A0, A1, A2, A3, D10, GND, MISO and more · connects to U1 ATMEGA328 / C2 0.1uF |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B23) | UART serial | Connect serial transmit and receive lines · Exposes D2, D3, D4, D5, D6, D7, D8 and more · connects to U1 ATMEGA328 / U3 TS3USB221A |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B25) | UART serial | Connect serial transmit and receive lines · Exposes DTR, GND, RXI_PROG, TXO_PROG, VCC · connects to C2 0.1uF / R8 1K |
<!-- catalogue-blocks:end -->
