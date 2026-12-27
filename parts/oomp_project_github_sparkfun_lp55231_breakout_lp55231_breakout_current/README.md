# Hardware/LP55231_breakout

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

OOMP matched **10 of 17 eligible references (58.8%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 30 other references. The PCB contains 29 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C4 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3 | 2 | [`electronic_capacitor_0603_470_nano_farad`](https://oom.lt/electronic_capacitor_0603_470_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3 | 3 | [`electronic_resistor_0603_150000_ohm`](https://oom.lt/electronic_resistor_0603_150000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5 | 2 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J2 | USER LED | 1X04_NO_SILK_ALL_ROUND | Component family was inferred, but package size was not. |
| J3 | USER LED | 1X04_NO_SILK_ALL_ROUND | Component family was inferred, but package size was not. |
| J4 | USER LED | 1X04_NO_SILK_ALL_ROUND | Component family was inferred, but package size was not. |
| LED1 | TRICOLOR-5050 | LED-TRICOLOR-5050 | The exact normalized component is not present in the OOMP parts directory. |
| LED2 | TRICOLOR-5050 | LED-TRICOLOR-5050 | The exact normalized component is not present in the OOMP parts directory. |
| LED3 | TRICOLOR-5050 | LED-TRICOLOR-5050 | The exact normalized component is not present in the OOMP parts directory. |
| U1 | LP55231WQFN | WQFN-24 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/LP55231_Breakout)


<!-- catalogue-blocks:start -->
## Functional blocks

JP4 to JP6 can ground the common cathodes of LED1 to LED3. J2 to J4 carry parallel user LED outputs. Check link states.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

17 blocks · 96 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B11) | LED controller | SCL and SDA reach U1. EN, INT, TRIG, VCC and VOUT also appear. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B12) | RGB output 1 | R, G and B share LED1. Pin 2 returns ground directly. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B13) | RGB output 2 | R, G and B share LED2. Pin 2 returns ground directly. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B14) | RGB output 3 | R, G and B share LED3. Pin 2 returns ground directly. |
<!-- catalogue-blocks:end -->
