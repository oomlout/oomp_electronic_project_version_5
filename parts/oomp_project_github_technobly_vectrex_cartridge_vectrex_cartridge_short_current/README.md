# hardware/vectrex-cartridge-short

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_technobly_vectrex_cartridge_vectrex_cartridge_short_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_technobly_vectrex_cartridge_vectrex_cartridge_short_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Back pin labels |
| :---: |
| ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **14 of 29 eligible references (48.3%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 21 other references. The PCB contains 31 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q2, Q3, Q4 | 3 | [`electronic_transistor_sot_23_bipolar_pnp_40_volt_600_milliamp_onsemi_mmbt4403`](https://oom.lt/electronic_transistor_sot_23_bipolar_pnp_40_volt_600_milliamp_onsemi_mmbt4403) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0805_3300_ohm`](https://oom.lt/electronic_resistor_0805_3300_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3 | 2 | [`electronic_resistor_0805_150_ohm`](https://oom.lt/electronic_resistor_0805_150_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0805_200_ohm`](https://oom.lt/electronic_resistor_0805_200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R12, R13, R14 | 3 | [`electronic_resistor_0603_0_ohm`](https://oom.lt/electronic_resistor_0603_0_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R22, R23, R24 | 3 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CON1 | vectrex-edge-connector | vectrex-cartridge:vectrex-edge-connector-thinner-no-soldermask-no-silk | No supported OOMP component family could be inferred. |
| D1 | ASMB-MTB0-0A3A2 | vectrex-cartridge:LED_Avago_PLCC4_3.2x2.8mm_CW | Component family was inferred, but package size was not. |
| H1 | 3.7mm | vectrex-cartridge:Mounting_Hole_D3.7mm | Component family was inferred, but package size was not. |
| H2 | 5.2mm | vectrex-cartridge:Mounting_Hole_D5.2mm | Component family was inferred, but package size was not. |
| H3 | 3.7mm | vectrex-cartridge:Mounting_Hole_D3.7mm | Component family was inferred, but package size was not. |
| JP1 | C_A15/A15/GND | vectrex-cartridge:R_0603_1608Metric_Jumper_12_Bridged | No supported OOMP component family could be inferred. |
| JP2 | PB6/A16/GND | vectrex-cartridge:R_0603_1608Metric_Jumper_12_Bridged | No supported OOMP component family could be inferred. |
| JP3 | IRQ/A17/GND | vectrex-cartridge:R_0603_1608Metric_Jumper_12_Bridged | No supported OOMP component family could be inferred. |
| JP4 | GND/A18/+5V | vectrex-cartridge:R_0603_1608Metric_Jumper_12_Bridged | No supported OOMP component family could be inferred. |
| SW1 | SW_DIP_x03 | vectrex-cartridge:SW_DIP_SPSTx03_Slide_6.7x9.18mm_W8.61mm_P2.54mm_LowProfile_NoSWSilk | No supported OOMP component family could be inferred. |
| U1 | SST39SF010A/020A/040A | Package_LCC:PLCC-32_11.4x14.0mm_P1.27mm | No supported OOMP component family could be inferred. |
| U2 | NC7ST08M5X (Do Not Substitute) | Package_TO_SOT_SMD:SOT-23-5_HandSoldering | No supported OOMP component family could be inferred. |
| U3 | SN74AHC1G04DBVR (Schmitt-Trigger) | Package_TO_SOT_SMD:SOT-23-5_HandSoldering | No supported OOMP component family could be inferred. |
| U4 | DS2431+ TO-92 | vectrex-cartridge:TO-92_Inline_BW_SMT | No supported OOMP component family could be inferred. |
| U5 | DS2431G+ 2-SFN | vectrex-cartridge:2SFN_6mmx6mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/technobly/vectrex-cartridge)
