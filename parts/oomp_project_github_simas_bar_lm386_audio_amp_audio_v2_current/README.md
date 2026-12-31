# AudioV2

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_simas_bar_lm386_audio_amp_audio_v2_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_simas_bar_lm386_audio_amp_audio_v2_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

## Component matching

OOMP matched **3 of 28 eligible references (10.7%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 14 other references. The PCB contains 24 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| R1, R2, R3 | 3 | [`electronic_resistor_quarter_watt_through_hole_10_ohm`](https://oom.lt/electronic_resistor_quarter_watt_through_hole_10_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| 5V | USB_A | Connector_USB:USB_A_CONNFLY_DS1095-WNR0 | No supported OOMP component family could be inferred. |
| 9V | Barrel_Jack_Switch | Connector_BarrelJack:BarrelJack_Wuerth_6941xx301002 | No supported OOMP component family could be inferred. |
| C1 | 1000uF | Capacitor_THT:CP_Radial_D10.0mm_P3.50mm | Component family was inferred, but package size was not. |
| C2 | 1000uF | Capacitor_THT:CP_Radial_D10.0mm_P3.50mm | Component family was inferred, but package size was not. |
| C3 | 1000uF | Capacitor_THT:CP_Radial_D10.0mm_P3.50mm | Component family was inferred, but package size was not. |
| C4 | 0.1uF | Capacitor_THT:C_Disc_D5.0mm_W2.5mm_P2.50mm | Component family was inferred, but package size was not. |
| C5 | 0.1uF | Capacitor_THT:C_Disc_D5.0mm_W2.5mm_P2.50mm | Component family was inferred, but package size was not. |
| C6 | 0.1uF | Capacitor_THT:C_Disc_D5.0mm_W2.5mm_P2.50mm | Component family was inferred, but package size was not. |
| C7 | 47pF | Capacitor_THT:C_Disc_D5.0mm_W2.5mm_P2.50mm | Component family was inferred, but package size was not. |
| C8 | 47pF | Capacitor_THT:C_Disc_D5.0mm_W2.5mm_P2.50mm | Component family was inferred, but package size was not. |
| C9 | 100uF | Capacitor_THT:CP_Radial_D4.0mm_P2.00mm | Component family was inferred, but package size was not. |
| C10 | 10uF | Capacitor_THT:CP_Radial_D4.0mm_P2.00mm | Component family was inferred, but package size was not. |
| C11 | 10uF | Capacitor_THT:CP_Radial_D4.0mm_P2.00mm | Component family was inferred, but package size was not. |
| C12 | 10uF | Capacitor_THT:CP_Radial_D4.0mm_P2.00mm | Component family was inferred, but package size was not. |
| J1 | AudioJack3 | Connector_Audio:Jack_3.5mm_CUI_SJ1-3525N_Horizontal | No supported OOMP component family could be inferred. |
| J2 | USB_A | Connector_USB:USB_A_CONNFLY_DS1095-WNR0 | No supported OOMP component family could be inferred. |
| J4 | Barrel_Jack_Switch | Connector_BarrelJack:BarrelJack_Wuerth_6941xx301002 | No supported OOMP component family could be inferred. |
| Left | Left | Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical | No supported OOMP component family could be inferred. |
| LS1 | Left | Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical | No supported OOMP component family could be inferred. |
| LS2 | Right | Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical | No supported OOMP component family could be inferred. |
| Right | Right | Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| RV1 | PotLog10K | Potentiometer_THT:Potentiometer_Alps_RK163_Dual_Horizontal | PCB pad count or mounting type conflicts with the inferred part. |
| U1 | LM386 | Package_DIP:DIP-8_W7.62mm | No supported OOMP component family could be inferred. |
| U2 | LM386 | Package_DIP:DIP-8_W7.62mm | No supported OOMP component family could be inferred. |
| U3 | LM386 | Package_DIP:DIP-8_W7.62mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/SimasBar/Lm386AudioAmp)
