<!-- oomp:reference:start -->
# Red Board

[Definition](../../config/part_details/oomp_project_github_sparkfun_red_board_edge_red_board_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_red_board_edge_red_board_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `d8550ce7f87d6f00b38769d53ed3ec442b1dfdd277cd05a674e8c381a535e53f`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_avr_sparkfun` · proposed · machine · 253 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_red_board_edge_red_board_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP13](oomp_normalized/presentation/functional_blocks.html#B19) | I²C access | Connect a controller to the clock and data pair · Exposes AD0, AD1, AD2, AD3, AD4/SDA, AD5/SCL · connects to U4 ATMEGA328P_TQFP |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B20) | UART serial | Connect serial transmit and receive lines · Exposes IO2, IO3, IO4, IO5, IO6, IO7, RX-I and more · connects to U4 ATMEGA328P_TQFP |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B21) | Control and status | Use the control or status pins · Exposes 3.3V, 5V, GND, RESET, VIN · connects to S1 RESET / C8 0.1uF |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B22) | I²C access + SPI access | Exposes AD4/SDA, AD5/SCL, AREF, GND, IO8, IO9, MISO and more · connects to U4 ATMEGA328P_TQFP / J2 ICSP |
<!-- catalogue-blocks:end -->
