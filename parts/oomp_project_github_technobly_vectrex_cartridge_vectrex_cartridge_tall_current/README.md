# hardware/vectrex-cartridge-tall

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_technobly_vectrex_cartridge_vectrex_cartridge_tall_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_technobly_vectrex_cartridge_vectrex_cartridge_tall_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **5 of 15 eligible references (33.3%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 14 other references. The PCB contains 18 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0805_3300_ohm`](https://oom.lt/electronic_resistor_0805_3300_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3 | 2 | [`electronic_resistor_0805_150_ohm`](https://oom.lt/electronic_resistor_0805_150_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0805_200_ohm`](https://oom.lt/electronic_resistor_0805_200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CON1 | vectrex-edge-connector | vectrex-cartridge:vectrex-edge-connector-thinner-no-soldermask | No supported OOMP component family could be inferred. |
| D1 | ASMB-MTB0-0A3A2 | vectrex-cartridge:LED_Avago_PLCC4_3.2x2.8mm_CW | Component family was inferred, but package size was not. |
| H1 | 3.7mm | vectrex-cartridge:Mounting_Hole_D3.7mm | Component family was inferred, but package size was not. |
| H2 | 5.2mm | vectrex-cartridge:Mounting_Hole_D5.2mm | Component family was inferred, but package size was not. |
| H3 | 3.7mm | vectrex-cartridge:Mounting_Hole_D3.7mm | Component family was inferred, but package size was not. |
| H4 | 4.2mm | vectrex-cartridge:Mounting_Hole_D4.2mm | Component family was inferred, but package size was not. |
| H5 | 4.2mm | vectrex-cartridge:Mounting_Hole_D4.2mm | Component family was inferred, but package size was not. |
| SW1 | SW_DIP_x03 | Button_Switch_SMD:SW_DIP_SPSTx03_Slide_6.7x9.18mm_W8.61mm_P2.54mm_LowProfile | No supported OOMP component family could be inferred. |
| U1 | AT27C256R-70PU / AT27C512R-70PU | Package_DIP:DIP-28_W15.24mm | No supported OOMP component family could be inferred. |
| U2 | DS2431+ TO-92 | vectrex-cartridge:TO-92_Inline_BW | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/technobly/vectrex-cartridge)
