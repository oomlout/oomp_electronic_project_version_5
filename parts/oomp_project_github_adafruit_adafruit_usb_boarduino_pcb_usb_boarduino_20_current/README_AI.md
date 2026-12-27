<!-- oomp:reference:start -->
# USB Boarduino 2.0

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_usb_boarduino_pcb_usb_boarduino_20_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_usb_boarduino_pcb_usb_boarduino_20_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `4ab6a0ebb82b78e198b90ce67e5c7c0130ef303c345c6e062fa2b5638b209eef`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_avr_adafruit` · proposed · machine · 133 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_usb_boarduino_pcb_usb_boarduino_20_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP4](oomp_normalized/presentation/functional_blocks.html#B11) | Control and status | Use the control or status pins · Exposes 3V, GND, RST, VCC · connects to S1 EVQQ2 / C4 0.1uF |
| [JA1](oomp_normalized/presentation/functional_blocks.html#B12) | Analog inputs | All six analog lines from channel 0 through channel 5 reach the AVR. |
| [JD1](oomp_normalized/presentation/functional_blocks.html#B13) | UART serial | Connect serial transmit and receive lines · Exposes DIGITAL2, DIGITAL3, DIGITAL4, DIGITAL5, DIGITAL6, DIGITAL7, RXD and more · connects to IC1 ATMEGA168P / IC2 FT232R |
| [JD2](oomp_normalized/presentation/functional_blocks.html#B14) | SPI access | Access the synchronous serial bus · Exposes AREF, DIGITAL8, DIGITAL9, DIGITAL10, GND, MISO, MOSI and more · connects to IC1 ATMEGA168P / JP3 PINHD-2X3 |
<!-- catalogue-blocks:end -->
