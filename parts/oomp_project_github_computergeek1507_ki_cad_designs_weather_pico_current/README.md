# Weather_Pico/Weather_Pico

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_computergeek1507_ki_cad_designs_weather_pico_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_computergeek1507_ki_cad_designs_weather_pico_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **4 of 21 eligible references (19.0%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 35 other references. The PCB contains 24 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| J7 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_quarter_watt_through_hole_10000_ohm`](https://oom.lt/electronic_resistor_quarter_watt_through_hole_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_quarter_watt_through_hole_220_ohm`](https://oom.lt/electronic_resistor_quarter_watt_through_hole_220_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_quarter_watt_through_hole_4700_ohm`](https://oom.lt/electronic_resistor_quarter_watt_through_hole_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 100uF | Capacitor_THT:CP_Radial_D5.0mm_P2.50mm | Component family was inferred, but package size was not. |
| C2 | 10uF | Capacitor_THT:CP_Radial_D5.0mm_P2.50mm | Component family was inferred, but package size was not. |
| D1 | LED | LED_THT:LED_D3.0mm | Component family was inferred, but package size was not. |
| H1 | MountingHole | MountingHole:MountingHole_3.7mm | Component family was inferred, but package size was not. |
| H2 | MountingHole | MountingHole:MountingHole_3.7mm | Component family was inferred, but package size was not. |
| H3 | MountingHole | MountingHole:MountingHole_3.7mm | Component family was inferred, but package size was not. |
| H4 | MountingHole | MountingHole:MountingHole_3.7mm | Component family was inferred, but package size was not. |
| J1 | Pwr In | TerminalBlock_Phoenix:TerminalBlock_Phoenix_MKDS-1,5-2_1x02_P5.00mm_Horizontal | No supported OOMP component family could be inferred. |
| J2 | 12V | Weather_Pico:BarrelJack_Horizontal | No supported OOMP component family could be inferred. |
| J3 | Rain 3 Adv | TerminalBlock_Phoenix:TerminalBlock_Phoenix_MKDS-1,5-3_1x03_P5.00mm_Horizontal | No supported OOMP component family could be inferred. |
| J4 | WIND | Connector_RJ:RJ12_Amphenol_54601 | No supported OOMP component family could be inferred. |
| J5 | RAIN 1 | Connector_RJ:RJ12_Amphenol_54601 | No supported OOMP component family could be inferred. |
| J6 | Rain 2 Serial | Connector_RJ:RJ45_Amphenol_54602-x08_Horizontal | No supported OOMP component family could be inferred. |
| J8 | DS18B20 | Connector_JST:JST_XH_B3B-XH-A_1x03_P2.50mm_Vertical | Component family was inferred, but package size was not. |
| SW1 | RUN | Button_Switch_THT:SW_PUSH_6mm | No supported OOMP component family could be inferred. |
| U1 | Pico | MCU_RaspberryPi_and_Boards:RPi_Pico_SMD_TH | No supported OOMP component family could be inferred. |
| U2 | L7805 | Package_TO_SOT_THT:TO-220-3_Vertical | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/computergeek1507/KiCad_Designs)
