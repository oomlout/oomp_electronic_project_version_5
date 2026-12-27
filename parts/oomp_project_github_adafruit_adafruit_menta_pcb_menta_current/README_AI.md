<!-- oomp:reference:start -->
# Menta

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_menta_pcb_menta_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_menta_pcb_menta_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `71888914bdff0f8dd7d00480d8bba80e7ff6792d0f9b7fdacd80cc05413e876d`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_avr_adafruit` · partial · machine · 141 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Review the 107 copper-only groups in the prototype area before whole-board reuse.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_menta_pcb_menta_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B10) | Analog inputs | All six analog lines from channel 0 through channel 5 reach the AVR. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B11) | Power and reset | The shield row repeats RST alongside +3V3, +5V, +9V and two returns. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B12) | SPI access | Access the synchronous serial bus · Exposes AREF, DIGITAL8, DIGITAL9, DIGITAL10, GND, MISO, MOSI and more · connects to IC1 ATMEGA168P / U$2 ARDUINO-NOHOLE |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B13) | UART serial | Connect serial transmit and receive lines · Exposes DIGITAL2, DIGITAL3, DIGITAL4, DIGITAL5, DIGITAL6, DIGITAL7, RXD and more · connects to IC1 ATMEGA168P / U$2 ARDUINO-NOHOLE |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B15) | UART serial | Connect serial transmit and receive lines · Exposes GND, RTS#, RXD, TXD, USB_5V · connects to IC1 ATMEGA168P / U$2 ARDUINO-NOHOLE |
| [PWR_SEL0](oomp_normalized/presentation/functional_blocks.html#B21) | 5V source selection | The selector exposes +5V, USB_5V and the 7805 output. Selection is unknown. |
<!-- catalogue-blocks:end -->
