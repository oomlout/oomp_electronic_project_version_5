# Hardware/SparkFun_Teensy_Adapter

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

OOMP matched **4 of 12 eligible references (33.3%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 23 other references. The PCB contains 18 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP1, JP6, JP7 | 3 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP8 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BAT1 | CoinCell | BATTCON_12MM_PTH | No supported OOMP component family could be inferred. |
| C1 | 10uF | CPOL-RADIAL-10UF-25V | Component family was inferred, but package size was not. |
| JP2 | POWER_JACKPTH_LOCK | POWER_JACK_PTH_LOCK | No supported OOMP component family could be inferred. |
| JP3 | JST2 | JST-2-PTH | No supported OOMP component family could be inferred. |
| JP9 | AVR_SPI_PRG_6PTH | 2X3 | No supported OOMP component family could be inferred. |
| JP10 | ARDUINO_R3_SHIELDUNO_R3_SHIELD_HOLES | UNO_R3_SHIELD_HOLES | No supported OOMP component family could be inferred. |
| JP11 | TEENSY-3.1SILK | TEENSY-3.1 | No supported OOMP component family could be inferred. |
| U1 | 5V | TO-220-ALT | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Teensy_Arduino_Shield_Adapter)


<!-- catalogue-blocks:start -->
## Functional blocks

SJ1 selects A4 or A6 for SDA. SJ2 selects A5 or A7 for SCL. JP4 may supply the ISP port. Coin cell serves RTC_BATT.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

14 blocks · 104 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B6) | Teensy I/O | AREF and ground reach JP11. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B7) | Teensy I/O | A8 and A9 reach JP11. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B8) | Teensy I/O | A10 and A11 reach JP11. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B9) | Teensy I/O | A14/DAC and PROG reach JP11. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B10) | Arduino bus | SPI and RX/TX pass between hosts. Check SDA/SCL jumpers. Analog and GPIO contacts fan out. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B11) | ISP header | MISO, MOSI, SCK and RESET share the host. Check JP4 before powering. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B12) | Teensy bus | SPI and RX/TX pass between hosts. Check SDA/SCL jumpers. Analog and GPIO contacts fan out. |
<!-- catalogue-blocks:end -->
