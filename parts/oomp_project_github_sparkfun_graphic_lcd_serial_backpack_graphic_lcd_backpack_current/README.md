# Hardware/Graphic LCD Backpack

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

OOMP matched **8 of 16 eligible references (50.0%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 21 other references. The PCB contains 27 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_20_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| JP1 | M04SMD | 1X04-SMD | PCB pad count or mounting type conflicts with the inferred part. |
| JP4 | M10X2SPECIAL | 2X10_LOCK_SPECIAL | No supported OOMP component family could be inferred. |
| Q1 | TRANSISTOR_PNPSMD | SOT23-3 | Component family was inferred, but package size was not. |
| R3 | TRIMPOTSMD | TRIMPOT-3MM | PCB pad count or mounting type conflicts with the inferred part. |
| U1 | V_REG_LDOSMD | SOT23-5 | No supported OOMP component family could be inferred. |
| U2 | ATMEGA168 | TQFP32-08 | No supported OOMP component family could be inferred. |
| U$2 | AVR_SPI_PRG_6PTH | 2X3 | No supported OOMP component family could be inferred. |
| Y1 | RESONATORSMD | RESONATOR-SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/GraphicLCD_Serial_Backpack)


<!-- catalogue-blocks:start -->
## Functional blocks

JP1 and JP2 carry UART and VIN. JP3 and JP4 carry the panel bus with RESET driven by PC3. MCU RST is separate at U$2. R3 sets contrast between 5V and VEE.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

15 blocks · 117 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B7) | Control and status | Use the control or status pins · Exposes 5V, A, CS1, CS2, D/I, DB0, DB1 and more · connects to JP4 M10X2SPECIAL / U2 ATMEGA168 |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B8) | UART serial | Connect serial transmit and receive lines · Exposes GND, RXD, TXD, VIN · connects to JP1 M04SMD / U2 ATMEGA168 |
<!-- catalogue-blocks:end -->
