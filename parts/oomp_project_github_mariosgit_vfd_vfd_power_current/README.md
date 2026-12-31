# PCB-KiCad/VFD-Power

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mariosgit_vfd_vfd_power_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mariosgit_vfd_vfd_power_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **8 of 27 eligible references (29.6%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 12 other references. The PCB contains 24 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_1206_4_7_nano_farad`](https://oom.lt/electronic_capacitor_1206_4_7_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C7 | 2 | [`electronic_capacitor_1206_100_nano_farad`](https://oom.lt/electronic_capacitor_1206_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R4 | 2 | [`electronic_resistor_1206_2700_ohm`](https://oom.lt/electronic_resistor_1206_2700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_1206_1500_ohm`](https://oom.lt/electronic_resistor_1206_1500_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_1206_39_ohm`](https://oom.lt/electronic_resistor_1206_39_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C3 | 10u | VFD-Power:153CLV-0807 | Component family was inferred, but package size was not. |
| C5 | C-EUC1206 | VFD-Power:C1206 | The component value could not be normalized into an OOMP ID. |
| C6 | CPOL-EU153CLV-0807 | VFD-Power:153CLV-0807 | Component family was inferred, but package size was not. |
| C8 | 1u | VFD-Power:153CLV-0505 | Component family was inferred, but package size was not. |
| D1 | 1N5818 | Diode_SMD:D_SMA_Handsoldering | Component family was inferred, but package size was not. |
| D2 | DIODE-SMB | VFD-Power:SMB | Component family was inferred, but package size was not. |
| F1 | Polyfuse | Fuse:Fuse_2920_7451Metric_Pad2.10x5.45mm_HandSolder | Component family was inferred, but package size was not. |
| FILLAMENT0 | MA04-1 | VFD-Power:MA04-1 | No supported OOMP component family could be inferred. |
| IC1 | 74132D | VFD-Power:SO14 | No supported OOMP component family could be inferred. |
| IC2 | XL6009 | VFD-Power:TO263-5 | No supported OOMP component family could be inferred. |
| IC3 | ZXBM5210 | VFD-Power:SO8 | No supported OOMP component family could be inferred. |
| L1 | SM-NE45 | VFD-Power:SM-NE45 | No supported OOMP component family could be inferred. |
| L2 | MS85 | VFD-Power:MS85 | No supported OOMP component family could be inferred. |
| L3 | DR125 | VFD-Power:DR125 | No supported OOMP component family could be inferred. |
| POWER0 | MA06-1 | VFD-Power:MA06-1 | No supported OOMP component family could be inferred. |
| R5 | 22 | VFD-Power:0411_15 | Component family was inferred, but package size was not. |
| TP2 | +5V | TestPoint:TestPoint_Pad_2.0x2.0mm | No supported OOMP component family could be inferred. |
| U3 | R-78B5.0-2.0 | Converter_DCDC:Converter_DCDC_RECOM_R-78B-2.0_THT | No supported OOMP component family could be inferred. |
| UNK50V0 | MA04-1 | VFD-Power:MA04-1 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/mariosgit/VFD)
