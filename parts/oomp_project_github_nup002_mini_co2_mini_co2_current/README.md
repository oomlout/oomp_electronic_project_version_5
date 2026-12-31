# hardware/pcb/miniCO2/ESP32/miniCO2

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_nup002_mini_co2_mini_co2_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_nup002_mini_co2_mini_co2_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Front pin labels | Back pin labels |
| :---: | :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) | ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **6 of 25 eligible references (24.0%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 19 other references. The PCB contains 25 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C4 | 1 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| F1 | 1 | [`electronic_fuse_0402_resettable`](https://oom.lt/electronic_fuse_0402_resettable) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R4, R6, R7 | 4 | [`electronic_resistor_0201_5100_ohm`](https://oom.lt/electronic_resistor_0201_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 2.2uF | Capacitor_SMD:C_0201_0603Metric | The exact normalized component is not present in the OOMP parts directory. |
| C2 | 2.2uF | Capacitor_SMD:C_0201_0603Metric | The exact normalized component is not present in the OOMP parts directory. |
| C3 | 2.2uF | Capacitor_SMD:C_0201_0603Metric | The exact normalized component is not present in the OOMP parts directory. |
| C5 | 22uF | Capacitor_SMD:C_0402_1005Metric | The exact normalized component is not present in the OOMP parts directory. |
| C6 | 22uF | Capacitor_SMD:C_0402_1005Metric | The exact normalized component is not present in the OOMP parts directory. |
| C7 | 100nF | Capacitor_SMD:C_0201_0603Metric | The exact normalized component is not present in the OOMP parts directory. |
| C8 | 22uF | Capacitor_SMD:C_0402_1005Metric | The exact normalized component is not present in the OOMP parts directory. |
| D1 | WS2812C-4020 | miniCO2:WS2812C-4020 | Component family was inferred, but package size was not. |
| D2 | ESD9B3.3ST5G | Diode_SMD:D_SOD-923 | Component family was inferred, but package size was not. |
| D3 | ESD9B3.3ST5G | Diode_SMD:D_SOD-923 | Component family was inferred, but package size was not. |
| D4 | ESD9B5.0ST5G | Diode_SMD:D_SOD-923 | Component family was inferred, but package size was not. |
| L1 | 0.47uH | Inductor_SMD:L_0603_1608Metric | The exact normalized component is not present in the OOMP parts directory. |
| P1 | USB_C_Plug_USB2.0 | miniCO2:U261-121N-4BS2S | Component family was inferred, but package size was not. |
| SW1 | SW_Push | miniCO2:LS75C2D-T | No supported OOMP component family could be inferred. |
| SW2 | SW_Push | miniCO2:LS75C2D-T | No supported OOMP component family could be inferred. |
| U1 | ESP32-C6-MINI-1/U | PCM_Espressif:ESP32-C6-MINI-1 | No supported OOMP component family could be inferred. |
| U2 | LM3281 | Package_BGA:Texas_DSBGA-6_0.95x1.488mm_Layout2x3_P0.4mm | No supported OOMP component family could be inferred. |
| U3 | SCD40-D-R2 | miniCO2:Sensirion_SCD4x-1EP_10.1x10.1mm_P1.25mm_EP4.8x4.8mm | No supported OOMP component family could be inferred. |
| U4 | SIT1552AI-JE-DCC-32.768D | miniCO2:SiT1552CSP_0.84x1.54 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/nup002/miniCO2)
