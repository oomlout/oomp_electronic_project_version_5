# Adafruit_5x5_NeoPixel_Grid_BFF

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

OOMP matched **5 of 33 eligible references (15.2%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 77 other references. The PCB contains 48 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3 | 3 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | MBR120 | SOD-123 | Component family was inferred, but package size was not. |
| E$1 | — | PCBFEAT-REV-040 | No supported OOMP component family could be inferred. |
| E$3 | — | ADAFRUIT_3.5MM | No supported OOMP component family could be inferred. |
| LED1 | WS2812B_SK6805_1515 | SK6805_1515 | Component family was inferred, but package size was not. |
| LED2 | WS2812B_SK6805_1515 | SK6805_1515 | Component family was inferred, but package size was not. |
| LED3 | WS2812B_SK6805_1515 | SK6805_1515 | Component family was inferred, but package size was not. |
| LED4 | WS2812B_SK6805_1515 | SK6805_1515 | Component family was inferred, but package size was not. |
| LED5 | WS2812B_SK6805_1515 | SK6805_1515 | Component family was inferred, but package size was not. |
| LED6 | WS2812B_SK6805_1515 | SK6805_1515 | Component family was inferred, but package size was not. |
| LED7 | WS2812B_SK6805_1515 | SK6805_1515 | Component family was inferred, but package size was not. |
| LED8 | WS2812B_SK6805_1515 | SK6805_1515 | Component family was inferred, but package size was not. |
| LED9 | WS2812B_SK6805_1515 | SK6805_1515 | Component family was inferred, but package size was not. |
| LED10 | WS2812B_SK6805_1515 | SK6805_1515 | Component family was inferred, but package size was not. |
| LED11 | WS2812B_SK6805_1515 | SK6805_1515 | Component family was inferred, but package size was not. |
| LED12 | WS2812B_SK6805_1515 | SK6805_1515 | Component family was inferred, but package size was not. |
| LED13 | WS2812B_SK6805_1515 | SK6805_1515 | Component family was inferred, but package size was not. |
| LED14 | WS2812B_SK6805_1515 | SK6805_1515 | Component family was inferred, but package size was not. |
| LED15 | WS2812B_SK6805_1515 | SK6805_1515 | Component family was inferred, but package size was not. |
| LED16 | WS2812B_SK6805_1515 | SK6805_1515 | Component family was inferred, but package size was not. |
| LED17 | WS2812B_SK6805_1515 | SK6805_1515 | Component family was inferred, but package size was not. |
| LED18 | WS2812B_SK6805_1515 | SK6805_1515 | Component family was inferred, but package size was not. |
| LED19 | WS2812B_SK6805_1515 | SK6805_1515 | Component family was inferred, but package size was not. |
| LED20 | WS2812B_SK6805_1515 | SK6805_1515 | Component family was inferred, but package size was not. |
| LED21 | WS2812B_SK6805_1515 | SK6805_1515 | Component family was inferred, but package size was not. |
| LED22 | WS2812B_SK6805_1515 | SK6805_1515 | Component family was inferred, but package size was not. |
| LED23 | WS2812B_SK6805_1515 | SK6805_1515 | Component family was inferred, but package size was not. |
| LED24 | WS2812B_SK6805_1515 | SK6805_1515 | Component family was inferred, but package size was not. |
| LED25 | WS2812B_SK6805_1515 | SK6805_1515 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-5x5-NeoPixel-Grid-BFF-PCB)


<!-- catalogue-blocks:start -->
## Functional blocks

25 pixels have successive DO to DI connections. SJ2, SJ3 and SJ4 select A1, A2 or A3 to LED1. JP1 and JP3 have paired castellations.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

13 blocks · 145 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED1](oomp_normalized/presentation/functional_blocks.html#B1) → [LED2](oomp_normalized/presentation/functional_blocks.html#B1) → [LED3](oomp_normalized/presentation/functional_blocks.html#B1) → [LED4](oomp_normalized/presentation/functional_blocks.html#B1) → [LED5](oomp_normalized/presentation/functional_blocks.html#B1) → [LED6](oomp_normalized/presentation/functional_blocks.html#B1) → [LED7](oomp_normalized/presentation/functional_blocks.html#B1) → [LED8](oomp_normalized/presentation/functional_blocks.html#B1) → [LED9](oomp_normalized/presentation/functional_blocks.html#B1) → [LED10](oomp_normalized/presentation/functional_blocks.html#B1) → [LED11](oomp_normalized/presentation/functional_blocks.html#B1) → [LED12](oomp_normalized/presentation/functional_blocks.html#B1) → [LED13](oomp_normalized/presentation/functional_blocks.html#B1) → [LED14](oomp_normalized/presentation/functional_blocks.html#B1) → [LED15](oomp_normalized/presentation/functional_blocks.html#B1) → [LED16](oomp_normalized/presentation/functional_blocks.html#B1) → [LED17](oomp_normalized/presentation/functional_blocks.html#B1) → [LED18](oomp_normalized/presentation/functional_blocks.html#B1) → [LED19](oomp_normalized/presentation/functional_blocks.html#B1) → [LED20](oomp_normalized/presentation/functional_blocks.html#B1) → [LED21](oomp_normalized/presentation/functional_blocks.html#B1) → [LED22](oomp_normalized/presentation/functional_blocks.html#B1) → [LED23](oomp_normalized/presentation/functional_blocks.html#B1) → [LED24](oomp_normalized/presentation/functional_blocks.html#B1) → [LED25](oomp_normalized/presentation/functional_blocks.html#B1)

Input side · SJ2.2, SJ3.2, SJ4.2, TP1.P$1

Output side · no further contact on this net
<!-- catalogue-blocks:end -->
