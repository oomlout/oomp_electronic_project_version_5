<!-- oomp:reference:start -->
# Adafruit USB Serial Char LCD

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_usb_serial_rgb_character_backpack_pcb_adafruit_usb_serial_char_lcd_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_usb_serial_rgb_character_backpack_pcb_adafruit_usb_serial_char_lcd_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `82d79fb1934f813de7cd3173d1f754500199d73aa783ebe17e234d3ba1fd479b`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_display_breakout_usb_uart_adafruit` · partial · machine · 116 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Verify IC2 AT90USB162 against the ATMEGA32U2 device mapping.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_usb_serial_rgb_character_backpack_pcb_adafruit_usb_serial_char_lcd_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [USB0](oomp_normalized/presentation/functional_blocks.html#B2) | USB data | Access the USB data pair · Exposes D+, D-, GND, VBUS · connects to CN1 miniB / R2 22 |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B8) | Control and status | Use the control or status pins · Exposes +5V, BLUE, CONTRAST, DB4, DB5, DB6, DB7 and more · connects to IC2 AT90USB162 / T3 MMBT222 |
| [U$1](oomp_normalized/presentation/functional_blocks.html#B9) | UART serial | Connect serial transmit and receive lines · Exposes +3V3, +5V, GND, PB0, PC2, PC4, PC7 and more · connects to IC2 AT90USB162 / ISP6 PINHD-2X3THM |
<!-- catalogue-blocks:end -->
