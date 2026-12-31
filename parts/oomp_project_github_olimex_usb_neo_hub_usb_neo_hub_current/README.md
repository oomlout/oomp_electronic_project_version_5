# HARDWARE/USB-NeoHub-Rev.A/USB-NeoHUB_Rev_A

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_olimex_usb_neo_hub_usb_neo_hub_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_olimex_usb_neo_hub_usb_neo_hub_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **12 of 30 eligible references (40.0%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 26 other references. The PCB contains 36 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C9, C10 | 3 | [`electronic_capacitor_0805_47_micro_farad`](https://oom.lt/electronic_capacitor_0805_47_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| PWR_IN1, PWR_OUT1 | 2 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R4, R5 | 4 | [`electronic_resistor_0402_5100_ohm`](https://oom.lt/electronic_resistor_0402_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C5 | NA(27pF/50V/5%/C0G/C0402) | OLIMEX_RLC-FP:C_0402_5MIL_DWS | The component value could not be normalized into an OOMP ID. |
| C6 | NA(27pF/50V/5%/C0G/C0402) | OLIMEX_RLC-FP:C_0402_5MIL_DWS | The component value could not be normalized into an OOMP ID. |
| C7 | NA(47uF/6.3V/20%/X5R/C0805) | OLIMEX_RLC-FP:C_0805_5MIL_DWS | The component value could not be normalized into an OOMP ID. |
| C8 | NA(47uF/6.3V/20%/X5R/C0805) | OLIMEX_RLC-FP:C_0805_5MIL_DWS | The component value could not be normalized into an OOMP ID. |
| MH1 | Mounting_Hole_NPTH | OLIMEX_Other-FP:Mounting_Hole_Drill-3.3mm_Clerance-7mm | Component family was inferred, but package size was not. |
| MH2 | Mounting_Hole_NPTH | OLIMEX_Other-FP:Mounting_Hole_Drill-3.3mm_Clerance-7mm | Component family was inferred, but package size was not. |
| Q1 | Q12MHz/20pF/10ppm/4P/3.2x2.5mm | OLIMEX_Crystal-FP:TSX-3.2x2.5mm_GND(3) | Component family was inferred, but package size was not. |
| R3 | 30.1k/1%/R0402 | OLIMEX_RLC-FP:R_0402_5MIL_DWS | The exact normalized component is not present in the OOMP parts directory. |
| Sign_Antistatic | Sign_Antistatic | OLIMEX_Signs-FP:Sign_Antistatic | No supported OOMP component family could be inferred. |
| Sign_CE | CE_Sign | OLIMEX_Signs-FP:CE_Sign | No supported OOMP component family could be inferred. |
| Sign_PB-Free | Sign_PB-Free | OLIMEX_Signs-FP:Sign_PB-Free | No supported OOMP component family could be inferred. |
| Sign_RecycleBin_1 | Sign_RecycleBin_1 | OLIMEX_Signs-FP:Sign_RecycleBin_1 | No supported OOMP component family could be inferred. |
| Sign_RoHS_1 | Sign_RoHS_1 | OLIMEX_Signs-FP:Sign_RoHS_1 | No supported OOMP component family could be inferred. |
| U1 | CH334S(SSOP-28) | OLIMEX_IC-FP:SSOP28 | No supported OOMP component family could be inferred. |
| U2 | CH217K(SOT23-6L) | OLIMEX_IC-FP:SOT23-6 | No supported OOMP component family could be inferred. |
| USB1 | USB-C-16P-F(A40-00119-A52-12) | OLIMEX_Connectors-FP:USB2.0_TYPE-C(A40-00119-A52-12)_Paste | Component family was inferred, but package size was not. |
| USB_HOST1 | USBB1-FRWH-4A(USB-Ax2) | OLIMEX_Connectors-FP:USB_TWO_LEVEL | No supported OOMP component family could be inferred. |
| USB_HOST2 | USBB1-FRWH-4A(USB-Ax2) | OLIMEX_Connectors-FP:USB_TWO_LEVEL | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/OLIMEX/USB-NeoHub)
