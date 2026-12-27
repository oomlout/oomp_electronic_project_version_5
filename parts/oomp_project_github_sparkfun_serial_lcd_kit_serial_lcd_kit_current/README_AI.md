<!-- oomp:reference:start -->
# Serial LCD Kit

[Definition](../../config/part_details/oomp_project_github_sparkfun_serial_lcd_kit_serial_lcd_kit_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_serial_lcd_kit_serial_lcd_kit_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `26fa87612827a4aa27fa7f1a00db99d45caff6ea83fccb07a5ffcd793b1a4d8d`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_display_breakout_uart_sparkfun` · proposed · machine · 97 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_serial_lcd_kit_serial_lcd_kit_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B5) | Control and status | Use the control or status pins · Exposes RESET · connects to C5 0.1uF / IC1 ATmega328-DIP-Prgrammed |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B6) | Analog channels A0 to A5 | Access the six ATmega328 analog inputs. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B7) | UART serial | Connect serial transmit and receive lines · Exposes 5V, D10, D11, D12, D13, GND, RX and more · connects to IC1 ATmega328-DIP-Prgrammed / J1 AVR_SPI_PRG_6PTH |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B9) | Serial display input | Connect a serial source to RX with 5V and ground. There is no TX contact on this header. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B10) | UART serial | Connect serial transmit and receive lines · Exposes 5V, DTR, GND, RX, TX · connects to IC1 ATmega328-DIP-Prgrammed / C5 0.1uF |
<!-- catalogue-blocks:end -->
