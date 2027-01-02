# Nes Sound Expansion YMF288 Famicom Horizontal/EPSM-Famicom

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_perkka2_epsm_epsm_famicom_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_perkka2_epsm_epsm_famicom_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **41 of 60 eligible references (68.3%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 2 other references. The PCB contains 60 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C7, C8, C10, C12, C13, C22, C23, C26 | 10 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4, C5, C9, C18, C19 | 6 | [`electronic_capacitor_0805_68_pico_farad`](https://oom.lt/electronic_capacitor_0805_68_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6, C11, C16, C17, C20, C21, C24, C25 | 8 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R3, R4, R17 | 4 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R6, R8 | 3 | [`electronic_resistor_0805_3000_ohm`](https://oom.lt/electronic_resistor_0805_3000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R7 | 2 | [`electronic_resistor_0805_680_ohm`](https://oom.lt/electronic_resistor_0805_680_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9, R10, R11, R12 | 4 | [`electronic_resistor_0805_47000_ohm`](https://oom.lt/electronic_resistor_0805_47000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R13, R14 | 2 | [`electronic_resistor_0805_8200_ohm`](https://oom.lt/electronic_resistor_0805_8200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R15, R16 | 2 | [`electronic_resistor_0805_22000_ohm`](https://oom.lt/electronic_resistor_0805_22000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C14 | 100uF | Capacitor_THT:CP_Radial_D5.0mm_P2.50mm | Component family was inferred, but package size was not. |
| C15 | 100uF | Capacitor_THT:CP_Radial_D5.0mm_P2.50mm | Component family was inferred, but package size was not. |
| J1 | CARTRIDGE_F | EPSM-Famicom:FC_CONN_F | Component family was inferred, but package size was not. |
| J2 | OUT_1 | Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J3 | EPSM_ADDRESSING | Connector_PinSocket_2.54mm:PinSocket_2x15_P2.54mm_Vertical_SMD | The board uses a pin socket. A pin header alone does not establish the correct mating part. |
| J4 | CONSOLE_M | EPSM-Famicom:HVC-ETROM-01 | Component family was inferred, but package size was not. |
| J5 | AudioJack4_SwitchTR1 | EPSM-Famicom:Jack_3.5mm_PJ311_Horizontal | No supported OOMP component family could be inferred. |
| Ref** | Val** | EPSM-Famicom:EPSM_silkscreen | No supported OOMP component family could be inferred. |
| U1 | 74LS174 | Package_SO:SOIC-16_3.9x9.9mm_P1.27mm | No supported OOMP component family could be inferred. |
| U2 | 74LS174 | Package_SO:SOIC-16_3.9x9.9mm_P1.27mm | No supported OOMP component family could be inferred. |
| U3 | 74LS139 | Package_SO:SOIC-16_3.9x9.9mm_P1.27mm | No supported OOMP component family could be inferred. |
| U4 | 74LS132 | Package_SO:SOIC-14_3.9x8.7mm_P1.27mm | No supported OOMP component family could be inferred. |
| U5 | YMF288 | EPSM-Famicom:SOP-28_7.5x12.8mm_P1.27mm | No supported OOMP component family could be inferred. |
| U6 | BU9480F | Package_SO:SOIC-8_5.275x5.275mm_P1.27mm | No supported OOMP component family could be inferred. |
| U7 | 74LS257 | Package_SO:SOIC-16_3.9x9.9mm_P1.27mm | No supported OOMP component family could be inferred. |
| U8 | 74LS257 | Package_SO:SOIC-16_3.9x9.9mm_P1.27mm | No supported OOMP component family could be inferred. |
| U9 | LM358 | Package_SO:SOIC-8_3.9x4.9mm_P1.27mm | No supported OOMP component family could be inferred. |
| U10 | 74LS257 | Package_SO:SOIC-16_3.9x9.9mm_P1.27mm | No supported OOMP component family could be inferred. |
| X1 | SG-8002CA | Oscillator:Oscillator_SMD_SeikoEpson_SG8002LB-4Pin_5.0x3.2mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/Perkka2/EPSM)
