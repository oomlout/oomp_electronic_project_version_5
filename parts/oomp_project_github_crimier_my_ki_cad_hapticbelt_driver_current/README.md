# Wearables/hapticbelt_driver/hapticbelt_driver

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_crimier_my_ki_cad_hapticbelt_driver_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_crimier_my_ki_cad_hapticbelt_driver_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **4 of 19 eligible references (21.1%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 25 other references. The PCB contains 19 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R4 | 3 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | BAV99 | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| D2 | BAV99 | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| D3 | BAV99 | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| J1 | FPC1 | hapticbelt_driver:FPC_4 | Component family was inferred, but package size was not. |
| J2 | FPC2 | hapticbelt_driver:FPC_4 | Component family was inferred, but package size was not. |
| J3 | OUTB | Connector_PinHeader_2.00mm:PinHeader_1x02_P2.00mm_Vertical | Component family was inferred, but package size was not. |
| J4 | OUTG | Connector_PinHeader_2.00mm:PinHeader_1x02_P2.00mm_Vertical | Component family was inferred, but package size was not. |
| J5 | OUTR | Connector_PinHeader_2.00mm:PinHeader_1x02_P2.00mm_Vertical | Component family was inferred, but package size was not. |
| J6 | FPCB1 | hapticbelt_driver:FPC_4_1mm | Component family was inferred, but package size was not. |
| J7 | FPCB2 | hapticbelt_driver:FPC_4_1mm | Component family was inferred, but package size was not. |
| Q1 | Q_PMOS_GSD | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q2 | Q_PMOS_GSD | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q3 | Q_PMOS_GSD | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| R1 | ? | Resistor_SMD:R_0603_1608Metric | The component value could not be normalized into an OOMP ID. |
| U1 | WS2818B | Package_SO:SOP-8_3.9x4.9mm_P1.27mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/CRImier/MyKiCad)
