# ir-irradiance-probe

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_antmicro_infrared_irradiance_probe_ir_irradiance_probe_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_antmicro_infrared_irradiance_probe_ir_irradiance_probe_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **23 of 54 eligible references (42.6%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 50 other references. The PCB contains 59 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3 | 2 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| C2, C5, C7, C8, C12 | 5 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| C6 | 1 | [`electronic_capacitor_0603_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| C14 | 1 | [`electronic_capacitor_0402_15_nano_farad`](https://oom.lt/electronic_capacitor_0402_15_nano_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| D7 | 1 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R6, R7 | 4 | [`electronic_resistor_0402_5100_ohm`](https://oom.lt/electronic_resistor_0402_5100_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R3 | 1 | [`electronic_resistor_0402_1200_ohm`](https://oom.lt/electronic_resistor_0402_1200_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R4, R8 | 2 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R5, R13 | 2 | [`electronic_resistor_0402_0_ohm`](https://oom.lt/electronic_resistor_0402_0_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R9, R11 | 2 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R10, R12 | 2 | [`electronic_resistor_0402_47000_ohm`](https://oom.lt/electronic_resistor_0402_47000_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C4 | C_10u_16V_0603 | antmicro-footprints:C_0603_1608Metric | Check the additional ratings 16V. |
| C9 | C_1n5_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C10 | C_180p_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C11 | C_180p_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C13 | C_10u_16V_0603 | antmicro-footprints:C_0603_1608Metric | Check the additional ratings 16V. |
| D1 | RB521S30T1G | antmicro-footprints:SOD-523 | Component family was inferred, but package size was not. |
| D2 | RB521S30T1G | antmicro-footprints:SOD-523 | Component family was inferred, but package size was not. |
| D3 | RB521S30T1G | antmicro-footprints:SOD-523 | Component family was inferred, but package size was not. |
| D4 | PESD5V0S2BQA | antmicro-footprints:TPD2E009DRTR | Component family was inferred, but package size was not. |
| D5 | PESD5V0S2BQA | antmicro-footprints:TPD2E009DRTR | Component family was inferred, but package size was not. |
| D6 | RB521S30T1G | antmicro-footprints:SOD-523 | Component family was inferred, but package size was not. |
| D10 | PESD5V0S2BQA | antmicro-footprints:TPD2E009DRTR | Component family was inferred, but package size was not. |
| D11 | PESD5V0S2BQA | antmicro-footprints:TPD2E009DRTR | Component family was inferred, but package size was not. |
| D12 | PESD5V0S2BQA | antmicro-footprints:TPD2E009DRTR | Component family was inferred, but package size was not. |
| D13 | PESD5V0S2BQA | antmicro-footprints:TPD2E009DRTR | Component family was inferred, but package size was not. |
| J1 | USB-C_CUI_UJC-HP-3-SMT-TR | antmicro-footprints:USB-C_Receptacle_CUI_UJC-HP-3-SMT-TR | Component family was inferred, but package size was not. |
| J2 | JST_SH_1x4_SM04B-SRSS-TB-LF-SN | antmicro-footprints:Conn_JST_SH_1x4_SM04B-SRSS-TB-LF-SN | Component family was inferred, but package size was not. |
| J3 | PinHeader_1x2_P2.54mm_Drill1.1mm_Horizontal | antmicro-footprints:PinHeader_1x02_P2.54mm_Horizontal | Component family was inferred, but package size was not. |
| J4 | Conn_BNC_031-70526-21 | antmicro-footprints:Conn_BNC_031-70526-21 | Component family was inferred, but package size was not. |
| L1 | L_4u7_0.4A_0805 | antmicro-footprints:L_0805_2012Metric | No supported OOMP component family could be inferred. |
| MP1 | MP_Pad6.2mm_Drill2.75mm | antmicro-footprints:MP_Pad6.2mm_Drill2.75mm | No supported OOMP component family could be inferred. |
| MP2 | MP_Pad6.2mm_Drill2.75mm | antmicro-footprints:MP_Pad6.2mm_Drill2.75mm | No supported OOMP component family could be inferred. |
| MP3 | MP_Pad6.2mm_Drill2.75mm | antmicro-footprints:MP_Pad6.2mm_Drill2.75mm | No supported OOMP component family could be inferred. |
| MP4 | MP_Pad6.2mm_Drill2.75mm | antmicro-footprints:MP_Pad6.2mm_Drill2.75mm | No supported OOMP component family could be inferred. |
| POT1 | POT_100k_R0141-2-100k | antmicro-footprints:POT_R0141-2 | No supported OOMP component family could be inferred. |
| POT2 | POT_100k_R0141-2-100k | antmicro-footprints:POT_R0141-2 | No supported OOMP component family could be inferred. |
| R14 | R_50R_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| SW1 | MSS3-V-T_R | antmicro-footprints:Switch_Slide_MSS3 | No supported OOMP component family could be inferred. |
| U1 | TLV70033_SC70 | antmicro-footprints:SC-70-5 | No supported OOMP component family could be inferred. |
| U2 | AD8604ARUZ | antmicro-footprints:TSSOP-14_4.4x5mm_P0.65mm | No supported OOMP component family could be inferred. |
| U3 | ADC101C027CIMK | antmicro-footprints:SOT-23-6 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/antmicro/infrared-irradiance-probe)
