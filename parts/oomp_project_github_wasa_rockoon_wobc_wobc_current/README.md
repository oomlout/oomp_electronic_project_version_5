# hardware/components/matsunaga/WOBC_無線点火装置/WOBC_無線点火装置

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_wasa_rockoon_wobc_wobc_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_wasa_rockoon_wobc_wobc_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **8 of 39 eligible references (20.5%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 0 other references. The PCB contains 50 footprints. Assembly placement coverage is unavailable. The match total includes 1 mounting hole. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4 | 2 | [`electronic_capacitor_1206_100_nano_farad`](https://oom.lt/electronic_capacitor_1206_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q1, Q2 | 2 | [`electronic_transistor_sot_23_bipolar_npn`](https://oom.lt/electronic_transistor_sot_23_bipolar_npn) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q4 | 1 | [`electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_60_volt_2n7002`](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_60_volt_2n7002) | Generic value, symbol and footprint agree with the populated matching rule; no manufacturer or MPN was supplied. | awaiting render |
| REF** | 1 | [`mechanical_mounting_hole_3_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BAT1 | ~ | 2pinconnector:3pin_connector | No supported OOMP component family could be inferred. |
| BZ1 | Buzzer | Buzzer_Beeper:Buzzer_15x7.5RM7.6 | No supported OOMP component family could be inferred. |
| CONNECTOR1 | ~ | MyConnector:8pin_looseconnector | Component family was inferred, but package size was not. |
| CONNECTOR2 | ~ | MyConnector:8pin_looseconnector | Component family was inferred, but package size was not. |
| CONNECTOR5 | ~ | MyConnector:4pin_looseconnector | Component family was inferred, but package size was not. |
| CONNECTOR6 | ~ | MyConnector:4pin_looseconnector | Component family was inferred, but package size was not. |
| D1 | LED | LEDS:SML-D12x1 | Component family was inferred, but package size was not. |
| D2 | 1N914 | Diode_THT:D_DO-35_SOD27_P7.62mm_Horizontal | Component family was inferred, but package size was not. |
| D3 | 1N914 | Diode_THT:D_DO-35_SOD27_P7.62mm_Horizontal | Component family was inferred, but package size was not. |
| FLIGHTPIN1 | ~ | 2pinconnector:2pin_connector | No supported OOMP component family could be inferred. |
| IGNITER1 | ~ | 2pinconnector:2pin_connector | No supported OOMP component family could be inferred. |
| Q3 | AO3401A | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| R1 | 470 | 2pinconnector:30mil | Component family was inferred, but package size was not. |
| R2 | 1000 | 2pinconnector:1.05K | Component family was inferred, but package size was not. |
| R3 | 1000 | 2pinconnector:1.05K | Component family was inferred, but package size was not. |
| R4 | 10000 | 2pinconnector:30mil | Component family was inferred, but package size was not. |
| R5 | 510 | 2pinconnector:1.05K | Component family was inferred, but package size was not. |
| R6 | 10000 | 2pinconnector:30mil | Component family was inferred, but package size was not. |
| R7 | 1000 | 2pinconnector:1.05K | Component family was inferred, but package size was not. |
| R8 | 100 | 2pinconnector:30mil | Component family was inferred, but package size was not. |
| R9 | 10000 | 2pinconnector:30mil | Component family was inferred, but package size was not. |
| R10 | 10000 | 2pinconnector:30mil | Component family was inferred, but package size was not. |
| R11 | 4.7 | 2pinconnector:30mil | Component family was inferred, but package size was not. |
| R12 | 4.7 | 2pinconnector:30mil | Component family was inferred, but package size was not. |
| R13 | 10000 | 2pinconnector:30mil | Component family was inferred, but package size was not. |
| R14 | 0.002 | 2pinconnector:0.002 | Component family was inferred, but package size was not. |
| RP1 | ~ | 2pinconnector:SeeedXiaoRP2040 | PCB pad count or mounting type conflicts with the inferred part. |
| SW1 | SW_DPDT_x2 | 2pinconnector:SW | No supported OOMP component family could be inferred. |
| TWE1 | ~ | 2pinconnector:TWELITE | No supported OOMP component family could be inferred. |
| U1 | LM2940 | Package_TO_SOT_SMD:TO-252-3_TabPin2 | No supported OOMP component family could be inferred. |
| U2 | INA226 | Package_SO:VSSOP-10_3x3mm_P0.5mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/wasa-rockoon/WOBC)
