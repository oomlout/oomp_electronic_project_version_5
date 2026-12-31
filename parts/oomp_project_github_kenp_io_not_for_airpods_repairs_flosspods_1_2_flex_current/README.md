# usb-c_internal_kits/flosspods_1_2_flex/flosspods_1_2_flex

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_kenp_io_not_for_airpods_repairs_flosspods_1_2_flex_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_kenp_io_not_for_airpods_repairs_flosspods_1_2_flex_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **5 of 20 eligible references (25.0%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 6 other references. The PCB contains 13 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| R1 | 1 | [`electronic_resistor_0201_150_ohm`](https://oom.lt/electronic_resistor_0201_150_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0201_100000_ohm`](https://oom.lt/electronic_resistor_0201_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0201_1000_ohm`](https://oom.lt/electronic_resistor_0201_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5 | 2 | [`electronic_resistor_0201_5100_ohm`](https://oom.lt/electronic_resistor_0201_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 1 uF | Capacitor_SMD:C_0201_0603Metric | The exact normalized component is not present in the OOMP parts directory. |
| C2 | 10 nF | Capacitor_SMD:C_0201_0603Metric | The exact normalized component is not present in the OOMP parts directory. |
| C3 | 330 nF | Capacitor_SMD:C_0402_1005Metric | The exact normalized component is not present in the OOMP parts directory. |
| CC1 | CC | TestPoint:TestPoint_Pad_D2.5mm | Component family was inferred, but package size was not. |
| CC2 | CC | TestPoint:TestPoint_Pad_D2.5mm | Component family was inferred, but package size was not. |
| CC3 | CC2 | TestPoint:TestPoint_Pad_D2.5mm | Component family was inferred, but package size was not. |
| D1 | D | Diode_SMD:D_SOD-523 | Component family was inferred, but package size was not. |
| D+1 | D+ | TestPoint:TestPoint_Pad_D2.5mm | Component family was inferred, but package size was not. |
| D-1 | D- | TestPoint:TestPoint_Pad_D2.5mm | Component family was inferred, but package size was not. |
| GND1 | GND | TestPoint:TestPoint_Pad_D2.5mm | No supported OOMP component family could be inferred. |
| U1 | AS3616Afake | flosspods_1_2_flex:AS3616Afake | No supported OOMP component family could be inferred. |
| U2 | flosspods_1_2_LightningMainBoard | flosspods_1_2_flex:flosspods_1_2_LightningMainBoard | No supported OOMP component family could be inferred. |
| U3 | PD006 | flosspods_1_2_flex:PD006 | No supported OOMP component family could be inferred. |
| U4 | JAE_DX07S016JA1R1500 | flosspods_1_2_flex:JAE_DX07S016JA1R1500 | No supported OOMP component family could be inferred. |
| VCC1 | VCC | TestPoint:TestPoint_Pad_D2.5mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/kenp-io/not-for-airpods-repairs)
