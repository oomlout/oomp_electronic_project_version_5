# Hardware/LilyPad_Arduino_SimpleSnap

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

OOMP matched **11 of 30 eligible references (36.7%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 37 other references. The PCB contains 45 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C4 | 2 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C9, C10 | 2 | [`electronic_capacitor_0402_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D4 | 1 | [`electronic_led_0603_yellow`](https://oom.lt/electronic_led_0603_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R9 | 2 | [`electronic_resistor_0402_330_ohm`](https://oom.lt/electronic_resistor_0402_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3 | 2 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BAT1 | BATTERY110-TABS | LIPO-110-TABS | No supported OOMP component family could be inferred. |
| C2 | 47uF | EIA3528 | Component family was inferred, but package size was not. |
| JP2 | ARDUINO_SERIAL_PROGRAMSMD | 1X06-SMD | PCB pad count or mounting type conflicts with the inferred part. |
| JP3 | M01SNAP-FEMALE_LARGE | SNAP-FEMALE | No supported OOMP component family could be inferred. |
| JP4 | M01SNAP-FEMALE_LARGE | SNAP-FEMALE | No supported OOMP component family could be inferred. |
| JP5 | M01SNAP-FEMALE_LARGE | SNAP-FEMALE | No supported OOMP component family could be inferred. |
| JP6 | M01SNAP-FEMALE_LARGE | SNAP-FEMALE | No supported OOMP component family could be inferred. |
| JP7 | M01SNAP-FEMALE_LARGE | SNAP-FEMALE | No supported OOMP component family could be inferred. |
| JP8 | M01SNAP-FEMALE_LARGE | SNAP-FEMALE | No supported OOMP component family could be inferred. |
| JP9 | M01SNAP-FEMALE_LARGE | SNAP-FEMALE | No supported OOMP component family could be inferred. |
| JP10 | M01SNAP-FEMALE_LARGE | SNAP-FEMALE | No supported OOMP component family could be inferred. |
| JP11 | M01SNAP-FEMALE_LARGE | SNAP-FEMALE | No supported OOMP component family could be inferred. |
| JP12 | M01SNAP-FEMALE_LARGE | SNAP-FEMALE | No supported OOMP component family could be inferred. |
| JP13 | M01SNAP-FEMALE_LARGE | SNAP-FEMALE | No supported OOMP component family could be inferred. |
| S2 | On/Off | AYZ0202 | No supported OOMP component family could be inferred. |
| S3 | Reset | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| U1 | ATMEGA328 | TQFP32-08 | No supported OOMP component family could be inferred. |
| U2 | MCP73831 | SOT23-5 | No supported OOMP component family could be inferred. |
| Y1 | 8MHz | RESONATOR-SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/LilyPad_Arduino_SimpleSnap)


<!-- catalogue-blocks:start -->
## Functional blocks

JP2 carries UART, FTDI_VCC and DTR reset. D11, D12 and D13 serve SPI programming. S2 selects the battery or FTDI rail. JP3 to JP13 expose four analog and five digital signals plus the supply pair.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

33 blocks · 101 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
