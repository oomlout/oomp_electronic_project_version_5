# hardware/v2/main_xml

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_watterott_web_radio_main_xml_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_watterott_web_radio_main_xml_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **7 of 122 eligible references (5.7%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 77 other references. The PCB contains 126 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2, C3 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C7, C11, C14 | 3 | [`electronic_capacitor_0603_10_nano_farad`](https://oom.lt/electronic_capacitor_0603_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| RJ_R5, RJ_R6 | 2 | [`electronic_resistor_0603_220_ohm`](https://oom.lt/electronic_resistor_0603_220_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| ARM0 | LM3S6950 | LQFP100 | No supported OOMP component family could be inferred. |
| ARM_C1 | 27pF | C0603 | No supported OOMP component family could be inferred. |
| ARM_C2 | 27pF | C0603 | No supported OOMP component family could be inferred. |
| ARM_C3 | 22pF | C0603 | No supported OOMP component family could be inferred. |
| ARM_C4 | 22pF | C0603 | No supported OOMP component family could be inferred. |
| ARM_C5 | 100nF | C0603 | No supported OOMP component family could be inferred. |
| ARM_C6 | 100nF | C0603 | No supported OOMP component family could be inferred. |
| ARM_C7 | 100nF | C0603 | No supported OOMP component family could be inferred. |
| ARM_C8 | 100nF | C0603 | No supported OOMP component family could be inferred. |
| ARM_C9 | 100nF | C0603 | No supported OOMP component family could be inferred. |
| ARM_C10 | 100nF | C0603 | No supported OOMP component family could be inferred. |
| ARM_C11 | 100nF | C0603 | No supported OOMP component family could be inferred. |
| ARM_C12 | 100nF | C0603 | No supported OOMP component family could be inferred. |
| ARM_Q1 | 8MHz | HC49UP | No supported OOMP component family could be inferred. |
| ARM_Q2 | 25MHz | HC49UP | No supported OOMP component family could be inferred. |
| ARM_R1 | 10k | R0603 | No supported OOMP component family could be inferred. |
| ARM_R2 | 10k | R0603 | No supported OOMP component family could be inferred. |
| ARM_R3 | 10k | R0603 | No supported OOMP component family could be inferred. |
| C1 | 22uF 63V | 153CLV-0810 | Component family was inferred, but package size was not. |
| C4 | 100uF | 153CLV-0810 | Component family was inferred, but package size was not. |
| C5 | 2uF | C0603 | The exact normalized component is not present in the OOMP parts directory. |
| C6 | 2uF | C0603 | The exact normalized component is not present in the OOMP parts directory. |
| C8 | 2uF | C0603 | The exact normalized component is not present in the OOMP parts directory. |
| C9 | 2uF | C0603 | The exact normalized component is not present in the OOMP parts directory. |
| C10 | 2uF | C0603 | The exact normalized component is not present in the OOMP parts directory. |
| C12 | 2uF | C0603 | The exact normalized component is not present in the OOMP parts directory. |
| C13 | 2uF | C0603 | The exact normalized component is not present in the OOMP parts directory. |
| C15 | 2uF | C0603 | The exact normalized component is not present in the OOMP parts directory. |
| D1 | Schottky 90V | DO214AA | Component family was inferred, but package size was not. |
| EXP0 | MA17-2 | MA17-2 | No supported OOMP component family could be inferred. |
| EXP_C1 | 100nF | C0603 | No supported OOMP component family could be inferred. |
| EXP_C2 | 100nF | C0603 | No supported OOMP component family could be inferred. |
| FM0 | FM25-S | SO8 | No supported OOMP component family could be inferred. |
| FM_C1 | 100nF | C0603 | No supported OOMP component family could be inferred. |
| FM_R1 | 47k | R0603 | No supported OOMP component family could be inferred. |
| FUSE0 | 1A | R1206 | No supported OOMP component family could be inferred. |
| GND0 | SMD2 | SMD1,27-2,54 | No supported OOMP component family could be inferred. |
| JTAG0 | MA10-2 | MA10-2 | No supported OOMP component family could be inferred. |
| L1 | 100uH | CDRH | Component family was inferred, but package size was not. |
| L2 | 10uH | L3216C | The exact normalized component is not present in the OOMP parts directory. |
| OUT0 | 1503_09 | 1503_09 | No supported OOMP component family could be inferred. |
| POE0 | TPS2375D | SO08 | No supported OOMP component family could be inferred. |
| POE+0 | SMD2 | SMD1,27-2,54 | No supported OOMP component family could be inferred. |
| POE_CLA0 | 4k7 | R0603 | No supported OOMP component family could be inferred. |
| POE_D1 | SMAJ58A | DO214AA | No supported OOMP component family could be inferred. |
| POE_DET0 | 24k | R0603 | No supported OOMP component family could be inferred. |
| POE_ILM0 | 100k | R0603 | No supported OOMP component family could be inferred. |
| PWR+0 | SMD2 | SMD1,27-2,54 | No supported OOMP component family could be inferred. |
| RJ0 | RJ45-8-POEWE | WE_POE | PCB pad count or mounting type conflicts with the inferred part. |
| RJ_C1 | 100nF | C0603 | The component value could not be normalized into an OOMP ID. |
| RJ_C2 | 10pF | C0603 | The component value could not be normalized into an OOMP ID. |
| RJ_C3 | 10nF | C0603 | The component value could not be normalized into an OOMP ID. |
| RJ_C4 | 10pF | C0603 | The component value could not be normalized into an OOMP ID. |
| RJ_C5 | 10pF | C0603 | The component value could not be normalized into an OOMP ID. |
| RJ_C6 | 100nF | C0603 | The component value could not be normalized into an OOMP ID. |
| RJ_C7 | 10pF | C0603 | The component value could not be normalized into an OOMP ID. |
| RJ_R1 | 50 | R0603 | The exact normalized component is not present in the OOMP parts directory. |
| RJ_R2 | 50 | R0603 | The exact normalized component is not present in the OOMP parts directory. |
| RJ_R3 | 50 | R0603 | The exact normalized component is not present in the OOMP parts directory. |
| RJ_R4 | 50 | R0603 | The exact normalized component is not present in the OOMP parts directory. |
| SD0 | MICRO-SD | MICRO-SD | No supported OOMP component family could be inferred. |
| SD_C1 | 100nF | C0603 | No supported OOMP component family could be inferred. |
| SD_C2 | 2uF | C0603 | No supported OOMP component family could be inferred. |
| SD_C3 | 2uF | C0805 | No supported OOMP component family could be inferred. |
| SD_Q1 | P-CHN* | MICRO3 | No supported OOMP component family could be inferred. |
| SD_R1 | 47k | R0603 | No supported OOMP component family could be inferred. |
| SD_R2 | 47k | R0603 | No supported OOMP component family could be inferred. |
| SD_R3 | 47k | R0603 | No supported OOMP component family could be inferred. |
| SD_R4 | 47k | R0603 | No supported OOMP component family could be inferred. |
| SD_R5 | 47k | R0603 | No supported OOMP component family could be inferred. |
| U1 | MAX5035BUSA | SO8 | No supported OOMP component family could be inferred. |
| U2 | LP2985-3V3 | SOT23-5 | No supported OOMP component family could be inferred. |
| U3 | LP2985-2V8 | SOT23-5 | No supported OOMP component family could be inferred. |
| U4 | LP2985-1V8 | SOT23-5 | No supported OOMP component family could be inferred. |
| USB0 | USB-A-S | USB-A-S | No supported OOMP component family could be inferred. |
| USB_C1 | 1uF | C0603 | No supported OOMP component family could be inferred. |
| USB_C2 | 10nF | C0603 | No supported OOMP component family could be inferred. |
| USB_C3 | 100nF | C0603 | No supported OOMP component family could be inferred. |
| USB_C4 | 4uF | C1206 | No supported OOMP component family could be inferred. |
| USB_L1 | 10uH | L4532M | Component family was inferred, but package size was not. |
| USB_Q1 | P-CHN | MICRO3 | No supported OOMP component family could be inferred. |
| USB_R1 | 47k | R0603 | No supported OOMP component family could be inferred. |
| USB_R2 | 4,7k | R0603 | No supported OOMP component family could be inferred. |
| VS0 | VS1053 | LQFP-48 | No supported OOMP component family could be inferred. |
| VS_C1 | 27pF | C0603 | No supported OOMP component family could be inferred. |
| VS_C2 | 27pF | C0603 | No supported OOMP component family could be inferred. |
| VS_C3 | 10nF | C0603 | No supported OOMP component family could be inferred. |
| VS_C4 | 10nF | C0603 | No supported OOMP component family could be inferred. |
| VS_C5 | 47nF | C0603 | No supported OOMP component family could be inferred. |
| VS_C6 | 1uF | C0603 | No supported OOMP component family could be inferred. |
| VS_C7 | 100nF | C0603 | No supported OOMP component family could be inferred. |
| VS_C8 | 100nF | C0603 | No supported OOMP component family could be inferred. |
| VS_C9 | 100nF | C0603 | No supported OOMP component family could be inferred. |
| VS_C10 | 100nF | C0603 | No supported OOMP component family could be inferred. |
| VS_C11 | 100nF | C0603 | No supported OOMP component family could be inferred. |
| VS_C12 | 100nF | C0603 | No supported OOMP component family could be inferred. |
| VS_C13 | 100nF | C0603 | No supported OOMP component family could be inferred. |
| VS_C14 | 100nF | C0603 | No supported OOMP component family could be inferred. |
| VS_CL0 | 10uF | C1812 | No supported OOMP component family could be inferred. |
| VS_CL2 | 3.3nF | C0603 | No supported OOMP component family could be inferred. |
| VS_CR0 | 10uF | C1812 | No supported OOMP component family could be inferred. |
| VS_CR2 | 3.3nF | C0603 | No supported OOMP component family could be inferred. |
| VS_GBUF0 | 0 | R0603 | No supported OOMP component family could be inferred. |
| VS_GND0 | 0 | R0603 | No supported OOMP component family could be inferred. |
| VS_Q1 | 12.288MHz | HC49UP | No supported OOMP component family could be inferred. |
| VS_R1 | 1M | R0603 | No supported OOMP component family could be inferred. |
| VS_R2 | 47k | R0603 | No supported OOMP component family could be inferred. |
| VS_R3 | 22 | R0603 | No supported OOMP component family could be inferred. |
| VS_R4 | 22 | R0603 | No supported OOMP component family could be inferred. |
| VS_R5 | 10 | R0603 | No supported OOMP component family could be inferred. |
| VS_R6 | 10k | R0603 | No supported OOMP component family could be inferred. |
| VS_R7 | 10k | R0603 | No supported OOMP component family could be inferred. |
| VS_RL0 | 470 | R0603 | No supported OOMP component family could be inferred. |
| VS_RR0 | 470 | R0603 | No supported OOMP component family could be inferred. |
| ~NUDEV~1 | GND-GNDA | GND-GNDA | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/watterott/WebRadio)
