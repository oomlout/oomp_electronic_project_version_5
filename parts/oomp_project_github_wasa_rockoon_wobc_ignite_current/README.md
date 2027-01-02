# hardware/components/Ignite/Ignite

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_wasa_rockoon_wobc_ignite_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_wasa_rockoon_wobc_ignite_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **14 of 26 eligible references (53.8%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 11 other references. The PCB contains 22 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C101 | 1 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C102 | 1 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| F101 | 1 | [`electronic_fuse_1206_resettable`](https://oom.lt/electronic_fuse_1206_resettable) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED101, LED102 | 2 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED103 | 1 | [`electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode`](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R101, R106, R108, R109 | 4 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R103, R104 | 2 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R105, R107 | 2 | [`electronic_resistor_0402_510_ohm`](https://oom.lt/electronic_resistor_0402_510_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D101 | D_Schottky | Diode_SMD:D_SOD-323 | More than one populated generic family rule matches this component. |
| D102 | D_Schottky | Diode_SMD:D_SOD-323 | More than one populated generic family rule matches this component. |
| J101 | IGNITER | Connector_JST:JST_PH_S2B-PH-K_1x02_P2.00mm_Horizontal | Component family was inferred, but package size was not. |
| J102 | LiPo 1 Cell | Connector_JST:JST_PH_S2B-PH-K_1x02_P2.00mm_Horizontal | Component family was inferred, but package size was not. |
| Q101 | Q_PMOS_GSD | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q102 | Q_NMOS_GSD | Package_TO_SOT_SMD:SOT-23-3 | Component family was inferred, but package size was not. |
| Q103 | Q_NPN_BEC | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| R102 | 50mΩ | Resistor_SMD:R_0805_2012Metric | The exact normalized component is not present in the OOMP parts directory. |
| REF** | Board_1U_60x60 | WOBCLibrary:Board_1U_60x60 | No supported OOMP component family could be inferred. |
| SW101 | Power Switch | Button_Switch_THT:SW_Slide_SPDT_Straight_CK_OS102011MS2Q | No supported OOMP component family could be inferred. |
| SW102 | Power Switch | Button_Switch_THT:SW_Slide_SPDT_Straight_CK_OS102011MS2Q | No supported OOMP component family could be inferred. |
| U101 | INA226 | Package_SO:VSSOP-10_3x3mm_P0.5mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/wasa-rockoon/WOBC)
