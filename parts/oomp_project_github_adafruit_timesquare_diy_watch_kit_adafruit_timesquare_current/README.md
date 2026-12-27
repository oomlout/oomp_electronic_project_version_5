# Adafruit_TIMESQUARE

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

OOMP matched **0 of 17 eligible references (0.0%)**. Those matches cover 0 distinct catalogue entries. The matcher excluded 13 other references. The PCB contains 20 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| — | 0 | — | No accepted matches | — |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BATT0 | CR2032 | CR2032-THRU | No supported OOMP component family could be inferred. |
| C1 | 0.1uF | C025-025X050 | Component family was inferred, but package size was not. |
| IC1 | DS1337 | DIL08-ROUND | No supported OOMP component family could be inferred. |
| IC2 | ATMEGA168PROUND | DIL28-3-ROUND | No supported OOMP component family could be inferred. |
| LED1 | BL-M15881B | SEGMENT_BL-M15A881 | Component family was inferred, but package size was not. |
| PLUS0 | 31-XXSKINNY | B3F-31XX-SKINNIER | No supported OOMP component family could be inferred. |
| Q1 | 32.768KHz | TC38H | Component family was inferred, but package size was not. |
| R1 | 47 | 0204_7 | Component family was inferred, but package size was not. |
| R2 | 47 | 0204_7 | Component family was inferred, but package size was not. |
| R3 | 47 | 0204_7 | Component family was inferred, but package size was not. |
| R4 | 47 | 0204_7 | Component family was inferred, but package size was not. |
| R5 | 47 | 0204_7 | Component family was inferred, but package size was not. |
| R6 | 47 | 0204_7 | Component family was inferred, but package size was not. |
| R7 | 47 | 0204_7 | Component family was inferred, but package size was not. |
| R8 | 47 | 0204_7 | Component family was inferred, but package size was not. |
| R10 | 10K | 0204_7 | Component family was inferred, but package size was not. |
| SET0 | 31-XXSKINNY | B3F-31XX-SKINNIER | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/TIMESQUARE-DIY-Watch-Kit)


<!-- catalogue-blocks:start -->
## Functional blocks

Q1 clocks DS1337 via X1 and X2. The MCU crystal-capable pins instead feed anode resistors. FTDI0 is marked DNP with RXD, TXD and C1 reset coupling.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

8 blocks · 87 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
