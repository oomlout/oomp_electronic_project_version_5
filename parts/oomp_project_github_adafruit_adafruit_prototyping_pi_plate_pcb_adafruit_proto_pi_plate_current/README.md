# Adafruit proto pi plate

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

OOMP matched **10 of 15 eligible references (66.7%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 1 other references. The PCB contains 16 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| CN4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1, J2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP2, JP4, JP5, JP6 | 5 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CN1 | 1X4-3.5MM | 1X04-3.5MM | Component family was inferred, but package size was not. |
| CN2 | 1X4-3.5MM | 1X04-3.5MM | Component family was inferred, but package size was not. |
| CN3 | 1X4-3.5MM | 1X04-3.5MM | Component family was inferred, but package size was not. |
| U$1 | RASPBERRYPI_BB | RASBERRYPI_SHIELD | No supported OOMP component family could be inferred. |
| U$2 | SMD-16SOIC | SO-16NMW | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Prototyping-Pi-Plate-PCB)


<!-- catalogue-blocks:start -->
## Functional blocks

U$2 is an SOIC prototype site isolated from the host. CN3 parallels CN4. The 3.5 mm rows differ from 2.54 mm pin headers.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

15 blocks · 113 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [CN4](oomp_normalized/presentation/functional_blocks.html#B1) | Spare contacts | Four independent paths parallel CN3 without a host assignment. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B2) | Pi serial buses | SDA and SCL parallel J1. RXD and TXD parallel J2. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B3) | Pi GPIO | GPIO4 and GPIO17 through GPIO25 as assigned on JP1. Check exact pin order. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B4) | Pi SPI | MISO, MOSI, SCLK and both selects parallel J3 with both supply rails. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B5) | SOIC breakout | Each row maps eight separate pins on the isolated U$2 prototype site. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B6) | SOIC breakout | Each row maps eight separate pins on the isolated U$2 prototype site. |
| [U$1](oomp_normalized/presentation/functional_blocks.html#B7) | Pi host | SCL and SDA reach J1. RXD and TXD reach J2. MISO, MOSI, SCLK and both selects reach J3. |
<!-- catalogue-blocks:end -->
