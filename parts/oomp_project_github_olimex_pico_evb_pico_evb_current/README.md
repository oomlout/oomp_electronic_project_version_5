# HARDWARE/PICO-EVB_Rev_A/PICO-EVB_Rev_A

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_olimex_pico_evb_pico_evb_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_olimex_pico_evb_pico_evb_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **49 of 97 eligible references (50.5%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 65 other references. The PCB contains 107 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2, C3, C6, C8, C9, C10 | 6 | [`electronic_capacitor_0805_47_micro_farad`](https://oom.lt/electronic_capacitor_0805_47_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C5, C7 | 3 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1, D2, D7, D8 | 4 | [`electronic_diode_switching_sod_123_onsemi_1n4148w`](https://oom.lt/electronic_diode_switching_sod_123_onsemi_1n4148w) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1, LED2, LED3, LED4 | 4 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED_IN1, LED_IN2, LED_IN3, LED_IN4, PWR_LED1 | 5 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| MH1, MH2 | 2 | [`mechanical_mounting_hole_2_1_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_2_1_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R3, R5, R7, R11, R12, R13, R14 | 8 | [`electronic_resistor_1206_150000_ohm`](https://oom.lt/electronic_resistor_1206_150000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R4, R6, R8 | 4 | [`electronic_resistor_1206_3900_ohm`](https://oom.lt/electronic_resistor_1206_3900_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9, R10, R17, R18, R23, R26, R27 | 7 | [`electronic_resistor_0402_2200_ohm`](https://oom.lt/electronic_resistor_0402_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R19, R20, R21, R22 | 4 | [`electronic_resistor_0402_47000_ohm`](https://oom.lt/electronic_resistor_0402_47000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R24, R25 | 2 | [`electronic_resistor_0402_5100_ohm`](https://oom.lt/electronic_resistor_0402_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| +5V0 | TESTPAD | OLIMEX_Other-FP:TEST_PAD40x70_SQUARE | No supported OOMP component family could be inferred. |
| C1 | NA(47uF/6.3V/20%/X5R/C0805) | OLIMEX_RLC-FP:C_0805_5MIL_DWS | The component value could not be normalized into an OOMP ID. |
| CON_REL1 | DG306-5.0-3P | OLIMEX_Connectors-FP:TB3-DG306-5.0_3P | No supported OOMP component family could be inferred. |
| CON_REL2 | DG306-5.0-3P | OLIMEX_Connectors-FP:TB3-DG306-5.0_3P | No supported OOMP component family could be inferred. |
| CON_REL3 | DG306-5.0-3P | OLIMEX_Connectors-FP:TB3-DG306-5.0_3P | No supported OOMP component family could be inferred. |
| CON_REL4 | DG306-5.0-3P | OLIMEX_Connectors-FP:TB3-DG306-5.0_3P | No supported OOMP component family could be inferred. |
| D3 | 1N4007/SMA | OLIMEX_Diodes-FP:SMA-KA | Component family was inferred, but package size was not. |
| D4 | 1N4007/SMA | OLIMEX_Diodes-FP:SMA-KA | Component family was inferred, but package size was not. |
| D5 | 1N4007/SMA | OLIMEX_Diodes-FP:SMA-KA | Component family was inferred, but package size was not. |
| D6 | 1N4007/SMA | OLIMEX_Diodes-FP:SMA-KA | Component family was inferred, but package size was not. |
| D9 | SMBJ6.0A | OLIMEX_Diodes-FP:DO214AA_1(K)-2(A) | Component family was inferred, but package size was not. |
| EXT1 | NA(HN1x18) | OLIMEX_Connectors-FP:HN1x18 | No supported OOMP component family could be inferred. |
| EXT2 | PN1x20 | OLIMEX_Connectors-FP:PN1x20 | No supported OOMP component family could be inferred. |
| EXT3 | PN1x20 | OLIMEX_Connectors-FP:PN1x20 | No supported OOMP component family could be inferred. |
| GND1 | TESTPAD | OLIMEX_Other-FP:TEST_PAD40x70_SQUARE | No supported OOMP component family could be inferred. |
| IN1 | DG306-5.0-3P | OLIMEX_Connectors-FP:TB3-DG306-5.0_3P | No supported OOMP component family could be inferred. |
| IN2 | DG306-5.0-3P | OLIMEX_Connectors-FP:TB3-DG306-5.0_3P | No supported OOMP component family could be inferred. |
| IN3 | DG306-5.0-3P | OLIMEX_Connectors-FP:TB3-DG306-5.0_3P | No supported OOMP component family could be inferred. |
| IN4 | DG306-5.0-3P | OLIMEX_Connectors-FP:TB3-DG306-5.0_3P | No supported OOMP component family could be inferred. |
| L1 | FB0805/600R/2A | OLIMEX_RLC-FP:L_0805_5MIL_DWS | No supported OOMP component family could be inferred. |
| MH3 | Mounting_Hole | OLIMEX_Other-FP:Mounting_Hole_Drill-3.3mm_Clerance-7mm | Component family was inferred, but package size was not. |
| MH4 | Mounting_Hole | OLIMEX_Other-FP:Mounting_Hole_Drill-3.3mm_Clerance-7mm | Component family was inferred, but package size was not. |
| MH5 | Mounting_Hole | OLIMEX_Other-FP:Mounting_Hole_Drill-3.3mm_Clerance-7mm | Component family was inferred, but package size was not. |
| MH6 | Mounting_Hole | OLIMEX_Other-FP:Mounting_Hole_Drill-3.3mm_Clerance-7mm | Component family was inferred, but package size was not. |
| OPT1 | PC817CS_CYPC817(C-TP2) | OLIMEX_Devices-FP:H11A817C_SMD(PC817X3NIP06)_FP | No supported OOMP component family could be inferred. |
| OPT2 | PC817CS_CYPC817(C-TP2) | OLIMEX_Devices-FP:H11A817C_SMD(PC817X3NIP06)_FP | No supported OOMP component family could be inferred. |
| OPT3 | PC817CS_CYPC817(C-TP2) | OLIMEX_Devices-FP:H11A817C_SMD(PC817X3NIP06)_FP | No supported OOMP component family could be inferred. |
| OPT4 | PC817CS_CYPC817(C-TP2) | OLIMEX_Devices-FP:H11A817C_SMD(PC817X3NIP06)_FP | No supported OOMP component family could be inferred. |
| PWR1 | DG306-5.0-2P | OLIMEX_Connectors-FP:TB2-DG306-5.0_2P | No supported OOMP component family could be inferred. |
| R15 | 24.9k/1%/R0402 | OLIMEX_RLC-FP:R_0402_5MIL_DWS | The exact normalized component is not present in the OOMP parts directory. |
| R16 | 6.81k/1%/R0402 | OLIMEX_RLC-FP:R_0402_5MIL_DWS | The exact normalized component is not present in the OOMP parts directory. |
| REL1 | RAS-0515 | OLIMEX_Relays-FP:Relay_RAS-05-15 | PCB pad count or mounting type conflicts with the inferred part. |
| REL2 | RAS-0515 | OLIMEX_Relays-FP:Relay_RAS-05-15 | PCB pad count or mounting type conflicts with the inferred part. |
| REL3 | RAS-0515 | OLIMEX_Relays-FP:Relay_RAS-05-15 | PCB pad count or mounting type conflicts with the inferred part. |
| REL4 | RAS-0515 | OLIMEX_Relays-FP:Relay_RAS-05-15 | PCB pad count or mounting type conflicts with the inferred part. |
| Sign_Antistatic | Sign_Antistatic | OLIMEX_Signs-FP:Sign_Antistatic | No supported OOMP component family could be inferred. |
| Sign_CE | CE_Sign | OLIMEX_Signs-FP:CE_Sign | No supported OOMP component family could be inferred. |
| Sign_High_Voltage | Sign_High_Voltage | OLIMEX_Signs-FP:Sign_High_Voltage | No supported OOMP component family could be inferred. |
| Sign_PB-Free | Sign_PB-Free | OLIMEX_Signs-FP:Sign_PB-Free | No supported OOMP component family could be inferred. |
| Sign_RecycleBin_1 | Sign_RecycleBin_1 | OLIMEX_Signs-FP:Sign_RecycleBin_1 | No supported OOMP component family could be inferred. |
| Sign_RoHS_1 | Sign_RoHS_1 | OLIMEX_Signs-FP:Sign_RoHS_1 | No supported OOMP component family could be inferred. |
| T1 | LMUN2235LT1G(SOT-23) | OLIMEX_Transistors-FP:SOT23 | Component family was inferred, but package size was not. |
| T2 | LMUN2235LT1G(SOT-23) | OLIMEX_Transistors-FP:SOT23 | Component family was inferred, but package size was not. |
| T3 | LMUN2235LT1G(SOT-23) | OLIMEX_Transistors-FP:SOT23 | Component family was inferred, but package size was not. |
| T4 | LMUN2235LT1G(SOT-23) | OLIMEX_Transistors-FP:SOT23 | Component family was inferred, but package size was not. |
| U1 | TPS2116 | OLIMEX_IC-FP:SOT-5X3 | No supported OOMP component family could be inferred. |
| UEXT1 | P-B-V-10-LF | OLIMEX_Connectors-FP:GBH-254-SMT-10 | No supported OOMP component family could be inferred. |
| USB-PWR1 | USB-C-16P-F(A40-00119-A52-12) | OLIMEX_Connectors-FP:USB2.0_TYPE-C(A40-00119-A52-12)_Paste | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/OLIMEX/PICO-EVB)
