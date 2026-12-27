# Hardware/Christmas_Kit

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

OOMP matched **1 of 14 eligible references (7.1%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 14 other references. The PCB contains 19 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| LED1 | GREEN | LED5MM | Component family was inferred, but package size was not. |
| LED2 | GREEN | LED5MM | Component family was inferred, but package size was not. |
| LED3 | GREEN | LED5MM | Component family was inferred, but package size was not. |
| LED4 | GREEN | LED5MM | Component family was inferred, but package size was not. |
| LED5 | GREEN | LED5MM | Component family was inferred, but package size was not. |
| LED6 | YELLOW | LED3MM | Component family was inferred, but package size was not. |
| LED7 | GREEN | LED5MM | Component family was inferred, but package size was not. |
| LED8 | GREEN | LED5MM | Component family was inferred, but package size was not. |
| LED9 | GREEN | LED5MM | Component family was inferred, but package size was not. |
| LED10 | GREEN | LED5MM | Component family was inferred, but package size was not. |
| R1 | 10K | AXIAL-0.3 | Component family was inferred, but package size was not. |
| U2 | ATTINY13DIP | DIP08 | No supported OOMP component family could be inferred. |
| U4 | AVR_SPI_PRG_6PTH | 2X3 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Through-Hole_Christmas_Kit)


<!-- catalogue-blocks:start -->
## Functional blocks

U4 shares MOSI, MISO and SCK with LED1, LED2 and yellow LED6 branches. JP1 carries supply and ground only.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

8 blocks · 38 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B5) | Power rails | Exposes GND, VCC |
<!-- catalogue-blocks:end -->
