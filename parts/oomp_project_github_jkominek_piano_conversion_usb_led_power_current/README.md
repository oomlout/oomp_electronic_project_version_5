# hardware/usb-led-power/usb-led-power

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_jkominek_piano_conversion_usb_led_power_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_jkominek_piano_conversion_usb_led_power_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **3 of 19 eligible references (15.8%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 11 other references. The PCB contains 19 footprints. Assembly placement coverage is unavailable. The match total includes 1 mounting hole. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| D1 | 1 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H2 | 1 | [`mechanical_mounting_hole_3_2_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | CP1_Small | Capacitors_THT:CP_Radial_D8.0mm_P3.50mm | Component family was inferred, but package size was not. |
| C2 | CP1_Small | Capacitors_THT:CP_Radial_D8.0mm_P3.50mm | Component family was inferred, but package size was not. |
| H1 | MountingHole_Pad | Mounting_Holes:MountingHole_3.2mm_M3_Pad_Via | Component family was inferred, but package size was not. |
| H3 | MountingHole_Pad | Mounting_Holes:MountingHole_3.2mm_M3_Pad_Via | Component family was inferred, but package size was not. |
| H4 | MountingHole_Pad | Mounting_Holes:MountingHole_3.2mm_M3_Pad_Via | Component family was inferred, but package size was not. |
| J0 | USB_B | Connectors:USB_B | No supported OOMP component family could be inferred. |
| J1 | Conn_01x02_Male | Pin_Headers:Pin_Header_Angled_1x02_Pitch2.54mm | Component family was inferred, but package size was not. |
| J2 | Conn_01x02_Male | Pin_Headers:Pin_Header_Angled_1x02_Pitch2.54mm | Component family was inferred, but package size was not. |
| J3 | Conn_01x02_Male | Pin_Headers:Pin_Header_Angled_1x02_Pitch2.54mm | Component family was inferred, but package size was not. |
| J4 | Conn_01x02_Male | Pin_Headers:Pin_Header_Angled_1x02_Pitch2.54mm | Component family was inferred, but package size was not. |
| PS1 | ITX0503SA-H | Converters_DCDC_ACDC:DCDC-Conv_RECOM_R-78S-0.1 | No supported OOMP component family could be inferred. |
| R1 | R_Small_US | Resistors_SMD:R_0805_HandSoldering | The component value could not be normalized into an OOMP ID. |
| U1 | CL220N5-G | TO_SOT_Packages_THT:TO-92-2pin_Inline_Narrow_Oval | Component family was inferred, but package size was not. |
| U2 | CL220N5-G | TO_SOT_Packages_THT:TO-92-2pin_Inline_Narrow_Oval | Component family was inferred, but package size was not. |
| U3 | CL220N5-G | TO_SOT_Packages_THT:TO-92-2pin_Inline_Narrow_Oval | Component family was inferred, but package size was not. |
| U4 | CL220N5-G | TO_SOT_Packages_THT:TO-92-2pin_Inline_Narrow_Oval | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/jkominek/piano-conversion)
