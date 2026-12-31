# environment-sensor

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_antmicro_environment_sensor_environment_sensor_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_antmicro_environment_sensor_environment_sensor_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **55 of 94 eligible references (58.5%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 97 other references. The PCB contains 109 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C9, C10 | 3 | [`electronic_capacitor_0402_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| C2, C3, C5, C6, C8, C12, C13, C15, C17, C18, C22, C25, C26, C27, C28 | 15 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| C4, C7, C11, C20, C24 | 5 | [`electronic_capacitor_0402_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| C14, C16 | 2 | [`electronic_capacitor_0402_16_pico_farad`](https://oom.lt/electronic_capacitor_0402_16_pico_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| FB1, FB2, FB3 | 3 | [`electronic_ferrite_bead_0603_600_ohm_500_milliamp`](https://oom.lt/electronic_ferrite_bead_0603_600_ohm_500_milliamp) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LD1, LD2 | 2 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R26 | 2 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R3, R4, R37, R38 | 4 | [`electronic_resistor_0402_5100_ohm`](https://oom.lt/electronic_resistor_0402_5100_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R5, R6, R7, R8, R9, R10, R13, R14, R20 | 9 | [`electronic_resistor_0402_0_ohm`](https://oom.lt/electronic_resistor_0402_0_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R12, R17 | 2 | [`electronic_resistor_0402_470_ohm`](https://oom.lt/electronic_resistor_0402_470_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R19, R24, R29, R32, R34, R36 | 6 | [`electronic_resistor_0402_100000_ohm`](https://oom.lt/electronic_resistor_0402_100000_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R27, R28 | 2 | [`electronic_resistor_0402_100_ohm`](https://oom.lt/electronic_resistor_0402_100_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BAT1 | BAT-HLD-012-SMT-TR | antmicro-footprints:BAT_BAT-HLD-012-SMT-TR | No supported OOMP component family could be inferred. |
| C19 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C21 | C_10p_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C23 | C_10p_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| D1 | ESD9X5.0ST5G | antmicro-footprints:SOD-923 | Component family was inferred, but package size was not. |
| D2 | ESD9X5.0ST5G | antmicro-footprints:SOD-923 | Component family was inferred, but package size was not. |
| D3 | ESD9X5.0ST5G | antmicro-footprints:SOD-923 | Component family was inferred, but package size was not. |
| D4 | ESD9X5.0ST5G | antmicro-footprints:SOD-923 | Component family was inferred, but package size was not. |
| D5 | TPD2E009_SOT-9X3 | antmicro-footprints:SOT-723 | Component family was inferred, but package size was not. |
| D6 | TPD2E009_SOT-9X3 | antmicro-footprints:SOT-723 | Component family was inferred, but package size was not. |
| D7 | ESD9X5.0ST5G | antmicro-footprints:SOD-923 | Component family was inferred, but package size was not. |
| D8 | TPD2E009_SOT-9X3 | antmicro-footprints:SOT-723 | Component family was inferred, but package size was not. |
| D9 | ESD9X5.0ST5G | antmicro-footprints:SOD-923 | Component family was inferred, but package size was not. |
| J1 | USB-C_GCT_USB4105-GF-A | antmicro-footprints:USB-C_Receptacle_GCT_USB4105-GF-A | Component family was inferred, but package size was not. |
| J2 | JST_SH_1x4_SM04B-SRSS-TB-LF-SN | antmicro-footprints:Conn_JST_SH_1x4_SM04B-SRSS-TB-LF-SN | Component family was inferred, but package size was not. |
| J3 | JST_SH_1x4_SM04B-SRSS-TB-LF-SN | antmicro-footprints:Conn_JST_SH_1x4_SM04B-SRSS-TB-LF-SN | Component family was inferred, but package size was not. |
| MP1 | MP_Pad5.4mm_Drill2.7mm | antmicro-footprints:MP_Pad5.4mm_Drill2.7mm | No supported OOMP component family could be inferred. |
| MP2 | MP_Pad5.4mm_Drill2.7mm | antmicro-footprints:MP_Pad5.4mm_Drill2.7mm | No supported OOMP component family could be inferred. |
| MP3 | MP_Pad5.4mm_Drill2.7mm | antmicro-footprints:MP_Pad5.4mm_Drill2.7mm | No supported OOMP component family could be inferred. |
| TP1 | TP_1.5mm_SMD | antmicro-footprints:TP_SMD_1.5mm | No supported OOMP component family could be inferred. |
| TP2 | TP_1.5mm_SMD | antmicro-footprints:TP_SMD_1.5mm | No supported OOMP component family could be inferred. |
| TP3 | TP_1.5mm_SMD | antmicro-footprints:TP_SMD_1.5mm | No supported OOMP component family could be inferred. |
| TP4 | TP_1.5mm_SMD | antmicro-footprints:TP_SMD_1.5mm | No supported OOMP component family could be inferred. |
| TP5 | TP_1.5mm_SMD | antmicro-footprints:TP_SMD_1.5mm | No supported OOMP component family could be inferred. |
| TP6 | TP_1.5mm_SMD | antmicro-footprints:TP_SMD_1.5mm | No supported OOMP component family could be inferred. |
| TP7 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP8 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP9 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP10 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP11 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP12 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| U1 | FT232R_QFN | antmicro-footprints:QFN-32-1EP_5x5mm | No supported OOMP component family could be inferred. |
| U2 | AP7370-33SA-7 | antmicro-footprints:SOT-23-3 | No supported OOMP component family could be inferred. |
| U3 | STM32G474CET6 | antmicro-footprints:LQFP-48_7x7mm_P0.5mm | No supported OOMP component family could be inferred. |
| U4 | MB85RC1MTPNF-G | antmicro-footprints:SOP-8_3.9x5.05mm_P1.27mm | No supported OOMP component family could be inferred. |
| U5 | SHT45 | antmicro-footprints:Sensirion_DFN-4-1.5x1.5x0.5mm_P0.8mm | No supported OOMP component family could be inferred. |
| U6 | BME280 | antmicro-footprints:LGA-8_2.5x2.5mm_BME280 | No supported OOMP component family could be inferred. |
| Y1 | Resonator_32.768kHz_ECX-31B | antmicro-footprints:Resonator_SMD_ECS_ECX-31B_3.2x1.5x0.9mm | No supported OOMP component family could be inferred. |
| Y2 | Resonator_8MHz_ABM3B | antmicro-footprints:Resonator_SMD_Abracon_ABM3B_5x3.2mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/antmicro/environment-sensor)
