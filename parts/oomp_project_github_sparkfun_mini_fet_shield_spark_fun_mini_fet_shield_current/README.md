# Hardware/SparkFun_Mini_FET_Shield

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

OOMP matched **16 of 23 eligible references (69.6%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 7 other references. The PCB contains 25 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3 | 2 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0402_1000000_ohm`](https://oom.lt/electronic_resistor_0402_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R10, R11, R12, R13, R14, R15, R16 | 8 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0402_180000_ohm`](https://oom.lt/electronic_resistor_0402_180000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| Q1 | FDMA1024NZ | MICROFET_2X2 | Component family was inferred, but package size was not. |
| Q2 | FDMA1024NZ | MICROFET_2X2 | Component family was inferred, but package size was not. |
| Q3 | FDMA1024NZ | MICROFET_2X2 | Component family was inferred, but package size was not. |
| Q4 | FDMA1024NZ | MICROFET_2X2 | Component family was inferred, but package size was not. |
| U1 | TPS61200 | DRC-S-PVSON-N10 | No supported OOMP component family could be inferred. |
| U2 | ARDUINO_MINI | ARDUINO_MINI | No supported OOMP component family could be inferred. |
| UNK2.2UH0 | 2.2uH | VLF4012A | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Mini_FET_Shield)


<!-- catalogue-blocks:start -->
## Functional blocks

Q1–4 provide eight gate and drain paths. Gate resistors return to ground. The 2.2UH reference is an inductor.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

11 blocks · 120 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U2](oomp_normalized/presentation/functional_blocks.html#B7) | Arduino Mini gate control | Eight GPIO paths reach the gates of the four dual MOSFETs alongside VCC and ground. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B8) | Input supply | The C3 positive node and ground reach the boost input. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B9) | Power rails | Shared contacts on GND, VCC. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B10) | Switched loads | Separate drain outputs from Q1 through Q4 reach this row. |
<!-- catalogue-blocks:end -->
