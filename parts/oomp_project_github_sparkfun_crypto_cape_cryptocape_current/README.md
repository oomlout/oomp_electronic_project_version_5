# Hardware/cryptocape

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

OOMP matched **32 of 44 eligible references (72.7%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 63 other references. The PCB contains 54 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C5, C6, C9, C10, C11, C14 | 10 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C7, C8, C12, C13 | 4 | [`electronic_capacitor_0603_2_2_nano_farad`](https://oom.lt/electronic_capacitor_0603_2_2_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3, JP4, JP7, JP8, JP13, JP14 | 6 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_11_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP6 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R12 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R7, R8, R9, R10, R11 | 6 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| AES1 | ATAES132 | SOIC8 | No supported OOMP component family could be inferred. |
| BAT1 | 3V | BATTCON_12MM | No supported OOMP component family could be inferred. |
| ECC1 | ATECC108 | SOIC8 | No supported OOMP component family could be inferred. |
| J1 | AVR_SPI_PRG_6PTH | 2X3 | No supported OOMP component family could be inferred. |
| RTC1 | DS3231M | SOIC8 | PCB pad count or mounting type conflicts with the inferred part. |
| SHA1 | ATSHA204 | SOIC8 | No supported OOMP component family could be inferred. |
| TPM1 | AT97SC3204T | TSSOP28 | No supported OOMP component family could be inferred. |
| U1 | 33mhz | CRYSTAL-OSC-SMD-5X3.2 | No supported OOMP component family could be inferred. |
| U2 | ATMEGA328P | TQFP32-08 | No supported OOMP component family could be inferred. |
| U3 | EEPROM-I2CSMD | SO08 | No supported OOMP component family could be inferred. |
| U$2 | BEAGLE_BONE_BLACK_CAPE | BEAGLE_BONE_BLACK_CAPE | No supported OOMP component family could be inferred. |
| Y2 | 8MHZ | RESONATOR-SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/CryptoCape)


<!-- catalogue-blocks:start -->
## Functional blocks

The cape shares I2C2 with RTC1 and U2. JP3 and JP4 can join separate serial nets. Verify reset and write protect links.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

42 blocks · 289 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP14](oomp_normalized/presentation/functional_blocks.html#B16) | RTC outputs | RTC1 provides 32KHZ and SQW contacts. |
| [JP13](oomp_normalized/presentation/functional_blocks.html#B17) | Write protect | A shunt can ground the U3 write protect pin. Check fitted state. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B18) | I2C2 access | I2C2_SCL to AES1. I2C2_SDA to AES1. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B19) | Host serial | D0 and D1 reach the host. Check both JP3 and JP4 before expecting a UART connection through to U2. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B20) | Analog access | A0 to U2. A1 to U2. A2 to U2. A3 to U2. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B21) | GPIO access | D2 to D10 connect to U2 alongside 3.3V and GND. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B22) | UART links | One data line per shunt. D0 and D1 are separate from the primed U2 nets unless linked. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B23) | UART links | One data line per shunt. D0 and D1 are separate from the primed U2 nets unless linked. |
| [U$2](oomp_normalized/presentation/functional_blocks.html#B24) | BeagleBone cape | I2C2_SCL and I2C2_SDA reach RTC1. D0 and D1 depend on JP3 and JP4 links to U2. Check SYS_RESET. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B25) | AVR programming | MISO, MOSI, SCK and AT328P_RST go to U2. Verify target 3.3V and GND. |
<!-- catalogue-blocks:end -->
