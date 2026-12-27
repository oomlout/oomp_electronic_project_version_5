# Adafruit CC3000 shield REV-B

[OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## Component matching

OOMP matched **18 of 29 eligible references (62.1%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 55 other references. The PCB contains 44 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0402_2_2_pico_farad`](https://oom.lt/electronic_capacitor_0402_2_2_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0402_10_pico_farad`](https://oom.lt/electronic_capacitor_0402_10_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C5 | 2 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6, C7, C8 | 3 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP4, JP5 | 3 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP6 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1 | 1 | [`electronic_led_0805_green`](https://oom.lt/electronic_led_0805_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0805_470_ohm`](https://oom.lt/electronic_resistor_0805_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3 | 2 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$35 | 1 | [`electronic_connector_u_fl_surface_mount_i_pex_u_fl_r_smt_1`](https://oom.lt/electronic_connector_u_fl_surface_mount_i_pex_u_fl_r_smt_1) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C3 | DNC_10pF | _0402 | The component value could not be normalized into an OOMP ID. |
| CN2 | microSD | MICROSD | Component family was inferred, but package size was not. |
| FB1 | Ferrite | _0805MP | The component value could not be normalized into an OOMP ID. |
| IC1 | 74AHC1G125 | SOT23-5L | No supported OOMP component family could be inferred. |
| L2 | 2.2nH | _0402 | The exact normalized component is not present in the OOMP parts directory. |
| SW1 | SPST_TACT-EVQQ2 | EVQ-Q2 | No supported OOMP component family could be inferred. |
| U1 | CC3000MOD | CC3000MOD | No supported OOMP component family could be inferred. |
| U2 | LT1117-3v | SOT223-R | No supported OOMP component family could be inferred. |
| U3 | 74HC4050D | SOIC16 | No supported OOMP component family could be inferred. |
| U$36 | ARDUINO_R3_ICSP | ARDUINOR3_ICSP | No supported OOMP component family could be inferred. |
| X1 | 2450AT18B100 | ANT_2500AT44M0400 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit_CC3000_Shield_PCB)


<!-- catalogue-blocks:start -->
## Functional blocks

U3 buffers SPI. IC1 gates the return path. L1 is DNP. Verify the selected RF path and ICSP links. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

30 blocks · 210 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U$36](oomp_normalized/presentation/functional_blocks.html#B12) | Arduino radio and card bus | SPI clock and data accompany radio and card selects, SPI_IRQ_3V and VBAT_EN_5V. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B14) | SPI and control | SPI clock, MOSI, MISO and CS reach the radio branch. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B15) | Serial access | RXD_3V and TXD_3V reach U1. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B16) | Host breakout | A0–5 reach the host. Check the shared pin labels before bus use. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B17) | SPI and control | SPI clock, MOSI, MISO and CS reach the radio branch. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B18) | Digital I/O | SD_CS, IRQ and VBAT_EN share the Arduino row. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B19) | Power and control | +5V, ground and reset share the host row. |
<!-- catalogue-blocks:end -->
