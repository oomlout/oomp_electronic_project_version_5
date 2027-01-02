# pcb/mega_adapter/adapter

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_modos_labs_glider_mega_adapter_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_modos_labs_glider_mega_adapter_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **4 of 16 eligible references (25.0%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 52 other references. The PCB contains 16 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| R3, R4 | 2 | [`electronic_resistor_0402_0_ohm`](https://oom.lt/electronic_resistor_0402_0_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R6 | 2 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | AFC24-S40FIA-00 | Connector_FFC-FPC:Omron_XF2M-4015-1A_1x40-1MP_P0.5mm_Horizontal | Component family was inferred, but package size was not. |
| J3 | FH12-50S-0.5SH | footprints:Xunpu_FPC-05F-50PH20_1x50-1MP_P0.50mm_Horizontal_Mirrored | Component family was inferred, but package size was not. |
| J4 | FPC-05F-33PH20 | footprints:Xunpu_FPC-05F-33PH20_1x33-1MP_P0.50mm_Horizontal | Component family was inferred, but package size was not. |
| J5 | FH34SRJ-34S-0.5SH | footprints:Hirose_FH34SRJ-34S-0.5SH_1x34-1MP_P0.50mm_Horizontal | Component family was inferred, but package size was not. |
| J6 | 502598-3993 | footprints:Molex_5025983993 | Component family was inferred, but package size was not. |
| J9 | FH28-50S-0.5SH | footprints:Xunpu_FPC-05F-50PH20_1x50-1MP_P0.50mm_Horizontal | Component family was inferred, but package size was not. |
| RN1 | 33 | Resistor_SMD:R_Array_Convex_4x0402 | The exact normalized component is not present in the OOMP parts directory. |
| RN2 | 33 | Resistor_SMD:R_Array_Convex_4x0402 | The exact normalized component is not present in the OOMP parts directory. |
| RN3 | 33 | Resistor_SMD:R_Array_Convex_4x0402 | The exact normalized component is not present in the OOMP parts directory. |
| RN4 | 33 | Resistor_SMD:R_Array_Convex_4x0402 | The exact normalized component is not present in the OOMP parts directory. |
| RN5 | 33 | Resistor_SMD:R_Array_Convex_4x0402 | The exact normalized component is not present in the OOMP parts directory. |
| RN6 | 33 | Resistor_SMD:R_Array_Convex_4x0402 | The exact normalized component is not present in the OOMP parts directory. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/Modos-Labs/Glider)
