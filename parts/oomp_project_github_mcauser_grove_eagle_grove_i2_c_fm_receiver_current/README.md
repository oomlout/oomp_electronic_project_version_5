# I2C FM Receiver/v1.0/Grove I2C FM Receiver v1.0

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mcauser_grove_eagle_grove_i2_c_fm_receiver_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mcauser_grove_eagle_grove_i2_c_fm_receiver_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## OOMP component placement

[![OOMP component placement](oomp_normalized/presentation/previews/board.webp)](oomp_normalized/presentation/data/generated_data/src/board.png)

## Other board views

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **9 of 32 eligible references (28.1%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 10 other references. The PCB contains 35 footprints. Assembly placement coverage is unavailable. The match total includes 1 mounting hole. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_0603_24_pico_farad`](https://oom.lt/electronic_capacitor_0603_24_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5 | 1 | [`electronic_capacitor_0603_1_nano_farad`](https://oom.lt/electronic_capacitor_0603_1_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_0_ohm`](https://oom.lt/electronic_resistor_0603_0_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$6 | 1 | [`mechanical_mounting_hole_2_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_2_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C12 | 100uF_10V | AVX-B | Component family was inferred, but package size was not. |
| C13 | 100uF_10V | AVX-B | Component family was inferred, but package size was not. |
| D6 | CESD5V0D1 | SOD123-2.7X1.6 | Component family was inferred, but package size was not. |
| D10 | CESD5V0D1 | SOD123-2.7X1.6 | Component family was inferred, but package size was not. |
| GND0 | PAD-TEST-POINT'4545' | TP_4545 | No supported OOMP component family could be inferred. |
| J2 | SMD_Grove_90D | 4P-SMD-2.0 | No supported OOMP component family could be inferred. |
| J3 | 8P-3.5mm-SMD | 8P-3.5-SMD | No supported OOMP component family could be inferred. |
| L1 | 2.5K_100M | L0603 | No supported OOMP component family could be inferred. |
| L3 | 2.5K_100M | L0603 | No supported OOMP component family could be inferred. |
| L4 | 100nH | L0603 | The exact normalized component is not present in the OOMP parts directory. |
| Q3 | 2N7002 | SOT23 | Component family was inferred, but package size was not. |
| Q5 | 2N7002 | SOT23 | Component family was inferred, but package size was not. |
| R25 | 4.7K | 1206-8-3.3X2.4 | PCB pad count or mounting type conflicts with the inferred part. |
| SCL0 | PAD-TEST-POINT'4545' | TP_4545 | No supported OOMP component family could be inferred. |
| SDA0 | PAD-TEST-POINT'4545' | TP_4545 | No supported OOMP component family could be inferred. |
| TP1 | PAD-TEST-POINT'4545' | TP_4545 | No supported OOMP component family could be inferred. |
| TP2 | PAD-TEST-POINT'4545' | TP_4545 | No supported OOMP component family could be inferred. |
| TP3 | PAD-TEST-POINT'4545' | TP_4545 | No supported OOMP component family could be inferred. |
| U1 | RDA5807M | MSOP10 | No supported OOMP component family could be inferred. |
| U2 | XC6206P282MR | SOT23 | No supported OOMP component family could be inferred. |
| UNK2V8 | PAD-TEST-POINT'4545' | TP_4545 | No supported OOMP component family could be inferred. |
| VCC0 | PAD-TEST-POINT'4545' | TP_4545 | No supported OOMP component family could be inferred. |
| X1 | A_CRYSTAL_5X12 | 4P_5X12 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/mcauser/Grove-Eagle)
