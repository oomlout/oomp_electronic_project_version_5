# Hardware/Binary_Blaster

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

OOMP matched **5 of 21 eligible references (23.8%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 32 other references. The PCB contains 35 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2, JP5, JP6, JP7 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BAT1 | AA | BATTERY-AA-KIT | No supported OOMP component family could be inferred. |
| BAT2 | AA | BATTERY-AA-KIT | No supported OOMP component family could be inferred. |
| C1 | 0.1uF | CAP-PTH-SMALL-KIT | Component family was inferred, but package size was not. |
| C2 | 0.1uF | CAP-PTH-SMALL-KIT | Component family was inferred, but package size was not. |
| JP3 | AVR_SPI_PRG_6NS | 2X3-NS | No supported OOMP component family could be inferred. |
| R1 | 10K | AXIAL-0.3-KIT | Component family was inferred, but package size was not. |
| S1 | Power | SWITCH-SPDT_KIT | No supported OOMP component family could be inferred. |
| S2 | SWITCH-SPDTKIT | SWITCH-SPDT_KIT | No supported OOMP component family could be inferred. |
| S3 | SWITCH-MOMENTARY-LEDEZ | TACTILE-PTH-LED-12MM-EZ | Component family was inferred, but package size was not. |
| S4 | SWITCH-MOMENTARY-LEDEZ | TACTILE-PTH-LED-12MM-EZ | Component family was inferred, but package size was not. |
| S5 | SWITCH-MOMENTARY-LEDEZ | TACTILE-PTH-LED-12MM-EZ | Component family was inferred, but package size was not. |
| S6 | SWITCH-MOMENTARY-LEDEZ | TACTILE-PTH-LED-12MM-EZ | Component family was inferred, but package size was not. |
| SG1 | BUZZER | BUZZER-12MM-KIT | No supported OOMP component family could be inferred. |
| U$1 | 7-SEGMENT-DISPLAY-1"-REDEZ | 7-SEGMENT-1_PTH-EZ | No supported OOMP component family could be inferred. |
| U$6 | 7-SEGMENT-DISPLAY-1"-REDEZ | 7-SEGMENT-1_PTH-EZ | No supported OOMP component family could be inferred. |
| U$7 | AVR-MEGA8-P-KEYED-14 | DIL28-3_KEYED-14 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Binary_Blaster)


<!-- catalogue-blocks:start -->
## Functional blocks

C, D and E serve segments and ISP. JP9 has a ground stroke across two pads. Check the illuminated switches and jumper states.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

24 blocks · 117 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B16) | Serial access | RX-I and TX-O reach the AVR. DTR couples through C2. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B24) | AVR serial programming | Programming lines C, D and E also serve segments. RESET, 3.3 V and ground complete the row. |
<!-- catalogue-blocks:end -->
