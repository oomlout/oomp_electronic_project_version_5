# Adafruit NeoPXL8 M0 Wing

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

OOMP matched **16 of 23 eligible references (69.6%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 29 other references. The PCB contains 32 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3 | 3 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP2, JP3, JP5, JP6, JP7, JP8, JP10, JP11 | 9 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP9 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_9_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP12 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_array_4_x_0603_convex_100_ohm_8_pin`](https://oom.lt/electronic_resistor_array_4_x_0603_convex_100_ohm_8_pin) | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CN1 | RJ45_V_UNSH | RJ45_VERTICAL_UNSHIELDED | Component family was inferred, but package size was not. |
| CN2 | RJ45_V_UNSH | RJ45_VERTICAL_UNSHIELDED | Component family was inferred, but package size was not. |
| IC1 | 74VHCT125 | TSSOP14 | No supported OOMP component family could be inferred. |
| IC2 | 74VHCT125 | TSSOP14 | No supported OOMP component family could be inferred. |
| IC3 | AP3602 | SOT23-6 | No supported OOMP component family could be inferred. |
| MS1 | FEATHERWING | FEATHERWING | No supported OOMP component family could be inferred. |
| NEO_OUT0 | HEADER-2X8 | 2X08 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-NeoPXL8-PCBs)


<!-- catalogue-blocks:start -->
## Functional blocks

M0 uses five TCC links. CN1 and CN2 carry pixel signals with returns. IC3 uses C3 across its pump pins. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

25 blocks · 159 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [MS1](oomp_normalized/presentation/functional_blocks.html#B9) | Feather M0 pixel control | Check the five TCC links for signal selection before driving the parallel pixel channels. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B10) | Host SPI and GPIO | MOSI, MISO, SCK and A0–5 run to the Feather row. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B11) | Host G | G contact reaches MS1. Check the per-pin map for selection links. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B12) | Host TX | TX contact reaches MS1. Check the per-pin map for selection links. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B13) | Host RX | RX contact reaches MS1. Check the per-pin map for selection links. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B14) | Host RESET | RESET contact reaches MS1. Check the per-pin map for selection links. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B15) | Power rails | Shared contacts on 3.3V. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B16) | Host AREF | AREF contact reaches MS1. Check the per-pin map for selection links. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B17) | Host SDA | SDA contact reaches MS1. Check the per-pin map for selection links. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B18) | Host SCL | SCL contact reaches MS1. Check the per-pin map for selection links. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B19) | Host D5 | D5 contact reaches MS1. Check the per-pin map for selection links. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B20) | Host I/O and power | D6 and D9–13 share EN, USB and VBAT on MS1. |
| [NEO_OUT0](oomp_normalized/presentation/functional_blocks.html#B21) | Pixel outputs | NEO0–7 fan out from R2 and R1 to CN2 and CN1. |
<!-- catalogue-blocks:end -->
