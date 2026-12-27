# hardware/Serial-LCD-Kit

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

OOMP matched **5 of 18 eligible references (27.8%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 21 other references. The PCB contains 20 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP4, JP7 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP6 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 22pF | CAP-PTH-SMALL2 | Component family was inferred, but package size was not. |
| C2 | 22pF | CAP-PTH-SMALL2 | Component family was inferred, but package size was not. |
| C3 | 10uF | CPOL-RADIAL-10UF-25V | Component family was inferred, but package size was not. |
| C4 | 0.1uF | CAP-PTH-SMALL2 | Component family was inferred, but package size was not. |
| C5 | 0.1uF | CAP-PTH-SMALL2 | Component family was inferred, but package size was not. |
| IC1 | ATmega328-DIP-Prgrammed | DIL28-3 | No supported OOMP component family could be inferred. |
| J1 | AVR_SPI_PRG_6PTH | 2X3 | No supported OOMP component family could be inferred. |
| JP1 | JST-PTH | JST-3-PTH | No supported OOMP component family could be inferred. |
| Q1 | 2N3904 | TO-92 | Component family was inferred, but package size was not. |
| R1 | 10k | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R4 | TRIMPOT-PTH-KNOB | 3386U | PCB pad count or mounting type conflicts with the inferred part. |
| U1 | LCD-16X2NOSILK | LCD-16X2_NOSILK | No supported OOMP component family could be inferred. |
| Y1 | 16MHz | HC49US | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Serial-LCD-Kit)


<!-- catalogue-blocks:start -->
## Functional blocks

JP1 and JP6 expose RX with 5V. JP4 adds TX and capacitive DTR reset, J1 accesses SPI programming. The panel uses DB4 to DB7 with DB0 to DB3 grounded.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

13 blocks · 97 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B5) | Control and status | Use the control or status pins · Exposes RESET · connects to C5 0.1uF / IC1 ATmega328-DIP-Prgrammed |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B6) | Analog channels A0 to A5 | Access the six ATmega328 analog inputs. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B7) | UART serial | Connect serial transmit and receive lines · Exposes 5V, D10, D11, D12, D13, GND, RX and more · connects to IC1 ATmega328-DIP-Prgrammed / J1 AVR_SPI_PRG_6PTH |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B9) | Serial display input | Connect a serial source to RX with 5V and ground. There is no TX contact on this header. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B10) | UART serial | Connect serial transmit and receive lines · Exposes 5V, DTR, GND, RX, TX · connects to IC1 ATmega328-DIP-Prgrammed / C5 0.1uF |
<!-- catalogue-blocks:end -->
