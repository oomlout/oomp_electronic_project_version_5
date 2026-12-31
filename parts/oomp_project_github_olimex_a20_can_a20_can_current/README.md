# A20-CAN_Rev_A

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_olimex_a20_can_a20_can_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_olimex_a20_can_a20_can_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **9 of 22 eligible references (40.9%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 25 other references. The PCB contains 34 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| PWRLED1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R6 | 2 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7 | 1 | [`electronic_resistor_1206_120_ohm`](https://oom.lt/electronic_resistor_1206_120_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8 | 1 | [`electronic_resistor_0603_680_ohm`](https://oom.lt/electronic_resistor_0603_680_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| 3.3V/5.0V1 | Opened(2-3)/Closed(1-2) | OLIMEX_Jumpers-FP:SJ_2_SMALL_12_TIED | No supported OOMP component family could be inferred. |
| CAN1 | TB3-3.5mm | OLIMEX_Connectors-FP:TB3-3.5mm | Component family was inferred, but package size was not. |
| CAN_T1 | Opened | OLIMEX_Jumpers-FP:SJ | Component family was inferred, but package size was not. |
| GND1 | TESTPAD | OLIMEX_Other-FP:TEST_PAD_40x70_Round | No supported OOMP component family could be inferred. |
| GPIO3 | GBH-254-SMT-40 | OLIMEX_Connectors-FP:GBH-254-SMT-40 | No supported OOMP component family could be inferred. |
| GPIO3_LIME1 | GPH127SMT-02x20 | OLIMEX_Connectors-FP:GPCB127SMT-02X20(YA-V36P-2X20-LF) | No supported OOMP component family could be inferred. |
| GPIO3_LIME2 | GPH127SMT-02x20 | OLIMEX_Connectors-FP:GPH127SMT-02X20(PA-V16X-2X20-LF) | No supported OOMP component family could be inferred. |
| MountingHole | Mounting_hole_3.3mm | OLIMEX_Other-FP:Mounting_hole_3.3mm | Component family was inferred, but package size was not. |
| R2 | NA | OLIMEX_RLC-FP:R_0603_5MIL_DWS | The component value could not be normalized into an OOMP ID. |
| R3 | NA(330R) | OLIMEX_RLC-FP:R_0603_5MIL_DWS | The component value could not be normalized into an OOMP ID. |
| U1 | MCP2551-I/SN(SOIC-8_150mil) | OLIMEX_IC-FP:SOIC-8_150mil | No supported OOMP component family could be inferred. |
| VDD1 | TESTPAD | OLIMEX_Other-FP:TEST_PAD40x70_SQUARE | No supported OOMP component family could be inferred. |
| VREF1 | TESTPAD | OLIMEX_Other-FP:TEST_PAD_40x70_Round | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/OLIMEX/A20-CAN)
