<!-- oomp:reference:start -->
# ESP8266 Thing Dev 4 H

[Definition](../../config/part_details/oomp_project_github_sparkfun_esp8266_thing_dev_4_h_esp8266_thing_dev_4_h_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_esp8266_thing_dev_4_h_esp8266_thing_dev_4_h_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `9647bf65711dc72a0476eb871a17b16c6992b9d2696ce0e05d7dc69ac9c7956b`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_wireless_sparkfun` · partial · machine · 205 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm U4. The FTS31XS-U value conflicts with the FT231XS symbol on SSOP20 lands.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_esp8266_thing_dev_4_h_esp8266_thing_dev_4_h_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP5](oomp_normalized/presentation/functional_blocks.html#B32) | VIN input | VIN and ground share JP3, the 2 mm JST at JP4 and the 3.5 mm terminal at JP6. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B33) | Serial and reset | U0RXI reaches the bridge through R12. U0TXO, RESET, GPIO2 and GPIO14 also reach this row. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B34) | Analog and I/O | ADC and GPIO0, 4, 5, 12, 13, 15 and 16 reach U2. Check boot and sleep links. |
<!-- catalogue-blocks:end -->
