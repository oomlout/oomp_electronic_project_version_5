# Hardware/Simon_Tilts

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

OOMP matched **6 of 29 eligible references (20.7%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 30 other references. The PCB contains 45 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2, JP5, JP6, JP7 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_9_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BAT1 | AA | BATTERY-AA-KIT | No supported OOMP component family could be inferred. |
| BAT2 | AA | BATTERY-AA-KIT | No supported OOMP component family could be inferred. |
| C1 | 0.1uF | CAP-PTH-SMALL-KIT | Component family was inferred, but package size was not. |
| C2 | 0.1uF | CAP-PTH-SMALL-KIT | Component family was inferred, but package size was not. |
| JP3 | AVR_SPI_PRG_6NS | 2X3-NS | No supported OOMP component family could be inferred. |
| LED0 | LED5MM-KIT | LED5MM-KIT | Component family was inferred, but package size was not. |
| LED1 | LED5MM-KIT | LED5MM-KIT | Component family was inferred, but package size was not. |
| LED2 | LED5MM-KIT | LED5MM-KIT | Component family was inferred, but package size was not. |
| LED3 | LED5MM-KIT | LED5MM-KIT | Component family was inferred, but package size was not. |
| LED4 | LED5MM-KIT | LED5MM-KIT | Component family was inferred, but package size was not. |
| LED5 | LED5MM-KIT | LED5MM-KIT | Component family was inferred, but package size was not. |
| R1 | 10K | AXIAL-0.3-KIT | Component family was inferred, but package size was not. |
| R2 | 100 | AXIAL-0.3-KIT | Component family was inferred, but package size was not. |
| R3 | 330 | AXIAL-0.3-KIT | Component family was inferred, but package size was not. |
| R4 | 330 | AXIAL-0.3-KIT | Component family was inferred, but package size was not. |
| R5 | 330 | AXIAL-0.3-KIT | Component family was inferred, but package size was not. |
| S1 | Power | SWITCH-SPDT_KIT | No supported OOMP component family could be inferred. |
| S2 | SWITCH-SPDTKIT | SWITCH-SPDT_KIT | No supported OOMP component family could be inferred. |
| SG1 | BUZZER | BUZZER-12MM-KIT | No supported OOMP component family could be inferred. |
| U$4 | TILT_SENSORV5 | TILT_SENSOR_V5 | No supported OOMP component family could be inferred. |
| U$5 | TILT_SENSORV5 | TILT_SENSOR_V5 | No supported OOMP component family could be inferred. |
| U$6 | TILT_SENSORV5 | TILT_SENSOR_V5 | No supported OOMP component family could be inferred. |
| U$7 | AVR-MEGA8-P-KEYED-14 | DIL28-3_KEYED-14 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Simon_Tilts)


<!-- catalogue-blocks:start -->
## Functional blocks

TILT-0 through TILT-2 have separate pull-ups. S2 links the buzzer to SCK. Verify both links per LED.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

24 blocks · 134 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP4](oomp_normalized/presentation/functional_blocks.html#B19) | Digital I/O | A3–5, D9, PB6, PB7 and MOSI reach the AVR. MOSI alone is a partial bus. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B20) | Serial access | RX-I and TX-O reach the AVR. DTR couples through C2. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B24) | Serial programming | MISO, MOSI and SCK share the programming rows with reset, supply and ground. |
<!-- catalogue-blocks:end -->
