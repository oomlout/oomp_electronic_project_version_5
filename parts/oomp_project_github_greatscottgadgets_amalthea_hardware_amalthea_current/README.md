# amalthea

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_greatscottgadgets_amalthea_hardware_amalthea_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_greatscottgadgets_amalthea_hardware_amalthea_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **21 of 41 eligible references (51.2%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 33 other references. The PCB contains 41 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C4, C5, C6, C9, C10, C11, C12, C13, C14 | 11 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0402_10_pico_farad`](https://oom.lt/electronic_capacitor_0402_10_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C7, C8 | 2 | [`electronic_capacitor_0402_1_8_pico_farad`](https://oom.lt/electronic_capacitor_0402_1_8_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R19 | 2 | [`electronic_resistor_0402_0_ohm`](https://oom.lt/electronic_resistor_0402_0_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7, R10, R13, R16 | 4 | [`electronic_resistor_0402_47_ohm`](https://oom.lt/electronic_resistor_0402_47_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | D_TVS | amalthea:DFN1006-2 | Component family was inferred, but package size was not. |
| D2 | D_TVS | amalthea:DFN1006-2 | Component family was inferred, but package size was not. |
| H1 | MountingHole | MountingHole:MountingHole_2.2mm_M2_Pad_Via | Component family was inferred, but package size was not. |
| H2 | MountingHole | MountingHole:MountingHole_2.2mm_M2_Pad_Via | Component family was inferred, but package size was not. |
| J1 | MEZZANINE | amalthea:Amphenol_10132797-03 | Component family was inferred, but package size was not. |
| J2 | SMA24 | amalthea:SMA-EDGE | Component family was inferred, but package size was not. |
| J3 | SMA09 | amalthea:SMA-EDGE | Component family was inferred, but package size was not. |
| L1 | 5.6nH | Inductor_SMD:L_0402_1005Metric | The exact normalized component is not present in the OOMP parts directory. |
| R8 | R | Resistor_SMD:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R9 | R | Resistor_SMD:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R11 | R | Resistor_SMD:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R12 | R | Resistor_SMD:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R14 | R | Resistor_SMD:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R15 | R | Resistor_SMD:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R17 | R | Resistor_SMD:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R18 | R | Resistor_SMD:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| T1 | BALUN24 | RF_Converter:Balun_Johanson_0896BM15A0001 | No supported OOMP component family could be inferred. |
| T2 | BALUN09 | RF_Converter:Balun_Johanson_0896BM15A0001 | No supported OOMP component family could be inferred. |
| U1 | AT86RF215IQ | Package_DFN_QFN:QFN-48-1EP_7x7mm_P0.5mm_EP5.6x5.6mm_ThermalVias | No supported OOMP component family could be inferred. |
| U2 | TCXO | Crystal:Crystal_SMD_2016-4Pin_2.0x1.6mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/greatscottgadgets/amalthea-hardware)
