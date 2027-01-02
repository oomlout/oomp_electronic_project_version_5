# Boards/Microcontrollers/SirIoT/ESP32/ESP32

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_vul_os_sirboard_esp32_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_vul_os_sirboard_esp32_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **19 of 42 eligible references (45.2%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 16 other references. The PCB contains 49 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_diode_tvs_array_sot_143_nxp_prtr5v0u2x`](https://oom.lt/electronic_diode_tvs_array_sot_143_nxp_prtr5v0u2x) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| F1 | 1 | [`electronic_fuse_0805_resettable`](https://oom.lt/electronic_fuse_0805_resettable) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_14_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_14_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_17_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_17_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| PWR | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_5100_ohm`](https://oom.lt/electronic_resistor_0603_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5, R6, R7, R8, R9, R14, R17, R18 | 9 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R16 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BOOT | SW_Push | Button_Switch_SMD:SW_SPST_B3U-1000P | No supported OOMP component family could be inferred. |
| C3 | 100uF | Capacitor_Tantalum_SMD:CP_EIA-3528-21_Kemet-B | Component family was inferred, but package size was not. |
| D2 | MBR120 | Diode_SMD:D_SOD-123F | Component family was inferred, but package size was not. |
| D3 | MBR120 | Diode_SMD:D_SOD-123F | Component family was inferred, but package size was not. |
| D4 | WS2812B | LED_SMD:LED_SK6812MINI_PLCC4_3.5x3.5mm_P1.75mm | Component family was inferred, but package size was not. |
| DNP1 | 47k | Resistor_SMD:R_0805_2012Metric | No supported OOMP component family could be inferred. |
| DNP2 | 47k | Resistor_SMD:R_0805_2012Metric | No supported OOMP component family could be inferred. |
| DNP3 | 47k | Resistor_SMD:R_0805_2012Metric | No supported OOMP component family could be inferred. |
| DNP4 | 47k | Resistor_SMD:R_0805_2012Metric | No supported OOMP component family could be inferred. |
| DNP5 | 47k | Resistor_SMD:R_0805_2012Metric | No supported OOMP component family could be inferred. |
| H1 | MountingHole | MountingHole:MountingHole_2.7mm_M2.5 | Component family was inferred, but package size was not. |
| H2 | MountingHole | MountingHole:MountingHole_2.7mm_M2.5 | Component family was inferred, but package size was not. |
| H3 | MountingHole | MountingHole:MountingHole_2.7mm_M2.5 | Component family was inferred, but package size was not. |
| H4 | MountingHole | MountingHole:MountingHole_2.7mm_M2.5 | Component family was inferred, but package size was not. |
| J1 | TYPE-C | SirBoardLibrary:USB_C | Component family was inferred, but package size was not. |
| J2 | Micro_SD_Card_Det_Hirose_DM3AT | SirBoardLibrary:microSD_Hirose_DM3AT | No supported OOMP component family could be inferred. |
| JST-SH | SirBlue | SirBoardLibrary:SirBlue_Connector | Component family was inferred, but package size was not. |
| Q1 | BSS138DW | Package_TO_SOT_SMD:SOT-363_SC-70-6 | Component family was inferred, but package size was not. |
| Q2 | MMBT2222A | Package_TO_SOT_SMD:SOT-363_SC-70-6 | Component family was inferred, but package size was not. |
| RESET | SW_Push | Button_Switch_SMD:SW_SPST_B3U-1000P | Component family was inferred, but package size was not. |
| U1 | CP2104 | Package_DFN_QFN:QFN-24-1EP_4x4mm_P0.5mm_EP2.6x2.6mm | Component family was inferred, but package size was not. |
| U2 | AZ1117-3.3 | Package_TO_SOT_SMD:SOT-223-3_TabPin2 | No supported OOMP component family could be inferred. |
| U3 | ESP32-WROOM-32D | SirBoardLibrary:ESP32-WROOM-32 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/vul-os/sirboard)
