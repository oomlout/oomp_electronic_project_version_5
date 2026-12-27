<!-- oomp:reference:start -->
# Xbee shield

[Definition](../../config/part_details/oomp_project_github_sparkfun_xbee_shield_xbee_shield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_xbee_shield_xbee_shield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `2336958c51cb734d9be2739a5aa18096413674481fb458d6cb548f5f9be05cb9`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_radio_shield_uart_sparkfun` · proposed · machine · 150 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_xbee_shield_xbee_shield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U1](oomp_normalized/presentation/functional_blocks.html#B13) | Arduino XBee interface | S2 routes the shifted serial path between UART_RX/TX and D_RX/TX. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B14) | Host serial row | D_RX and D_TX reach SJ3 and SJ1. Verify S2. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B15) | Host breakout | Arduino row includes AREF and ground. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B16) | XBee data | DIN, DOUT, DTR, reset and RSSI reach U2. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B17) | Digital I/O | DIO lines, CTS and RTS reach U2. |
| [U2](oomp_normalized/presentation/functional_blocks.html#B18) | XBee module rows | DIN and DOUT accompany CTS, RTS, reset and digital I/O. SJ2 can couple DIO3 to RST. |
<!-- catalogue-blocks:end -->
