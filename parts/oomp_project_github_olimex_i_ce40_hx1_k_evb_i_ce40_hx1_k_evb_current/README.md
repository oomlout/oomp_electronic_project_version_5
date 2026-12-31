# iCE40HX1K-EVB_Rev_B

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_olimex_i_ce40_hx1_k_evb_i_ce40_hx1_k_evb_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_olimex_i_ce40_hx1_k_evb_i_ce40_hx1_k_evb_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **43 of 73 eligible references (58.9%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 68 other references. The PCB contains 85 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C7, C8, C9, C10 | 6 | [`electronic_capacitor_0603_22_micro_farad`](https://oom.lt/electronic_capacitor_0603_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4, C11, C12, C13, C14, C15, C16, C17, C18, C21, C22, C23, C24, C25, C26, C28 | 17 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5, C6 | 2 | [`electronic_capacitor_0805_47_micro_farad`](https://oom.lt/electronic_capacitor_0805_47_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| CDone1 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1, LED2, PWRLED1 | 3 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R4, R11, R15, R16, R17 | 6 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R12, R13, R14 | 4 | [`electronic_resistor_0402_2200_ohm`](https://oom.lt/electronic_resistor_0402_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R9, R10, R18 | 4 | [`electronic_resistor_0402_22_ohm`](https://oom.lt/electronic_resistor_0402_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| 3.3V_E1 | Opened | OLIMEX_Jumpers-FP:SJ | No supported OOMP component family could be inferred. |
| BUT1 | T1107A(6x3,8x2,5MM) | OLIMEX_Buttons-FP:T1107A(6x3,8x2,5MM) | No supported OOMP component family could be inferred. |
| BUT2 | T1107A(6x3,8x2,5MM) | OLIMEX_Buttons-FP:T1107A(6x3,8x2,5MM) | No supported OOMP component family could be inferred. |
| C19 | NA(100nF) | OLIMEX_RLC-FP:C_0402_5MIL_DWS | The component value could not be normalized into an OOMP ID. |
| C20 | NA(100nF) | OLIMEX_RLC-FP:C_0402_5MIL_DWS | The component value could not be normalized into an OOMP ID. |
| C27 | NA(100nF) | OLIMEX_RLC-FP:C_0402_5MIL_DWS | The component value could not be normalized into an OOMP ID. |
| CR1 | Oscillator-100MHZ_TXC-7W | OLIMEX_Crystal-FP:Oscillator_7.0x5.0mm | Component family was inferred, but package size was not. |
| D1 | SMBJ6.0A | OLIMEX_Diodes-FP:DO214AA | Component family was inferred, but package size was not. |
| D2 | 1N5819(S4SOD-123) | OLIMEX_Diodes-FP:SOD-123_1C-2A_KA | Component family was inferred, but package size was not. |
| FUSE1 | NA(5025) | OLIMEX_Devices-FP:FUSE-5025 | Component family was inferred, but package size was not. |
| GND1 | TESTPAD | OLIMEX_Other-FP:TEST_PAD40x70_SQUARE | No supported OOMP component family could be inferred. |
| GPIO1 | BH34R | OLIMEX_Connectors-FP:BH34R | No supported OOMP component family could be inferred. |
| L1 | 2.2uH/1.5A/DCR<0.1R/CD32 | OLIMEX_RLC-FP:CD32 | No supported OOMP component family could be inferred. |
| L2 | 2.2uH/1.5A/DCR<0.1R/CD32 | OLIMEX_RLC-FP:CD32 | No supported OOMP component family could be inferred. |
| MountingHole | Mounting_hole_3.3mm | OLIMEX_Other-FP:Mounting_hole_3.3mm | Component family was inferred, but package size was not. |
| PGM1 | BH10S | OLIMEX_Connectors-FP:UEXT_ML10 | No supported OOMP component family could be inferred. |
| PWR1 | PWRJ-2mm(YDJ-1136) | OLIMEX_Connectors-FP:PWRJ-2mm(YDJ-1136) | No supported OOMP component family could be inferred. |
| R5 | 4.99k/1% | OLIMEX_RLC-FP:R_0402_5MIL_DWS | The exact normalized component is not present in the OOMP parts directory. |
| R6 | 1.1k/1% | OLIMEX_RLC-FP:R_0402_5MIL_DWS | The exact normalized component is not present in the OOMP parts directory. |
| R7 | 4.99k/1% | OLIMEX_RLC-FP:R_0402_5MIL_DWS | The exact normalized component is not present in the OOMP parts directory. |
| R8 | 4.99k/1% | OLIMEX_RLC-FP:R_0402_5MIL_DWS | The exact normalized component is not present in the OOMP parts directory. |
| R19 | NA(22R) | OLIMEX_RLC-FP:R_0402_5MIL_DWS | The component value could not be normalized into an OOMP ID. |
| RESET1 | T1107A(6x3,8x2,5MM) | OLIMEX_Buttons-FP:T1107A(6x3,8x2,5MM) | Component family was inferred, but package size was not. |
| RxD_E1 | Opened | OLIMEX_Jumpers-FP:SJ | Component family was inferred, but package size was not. |
| TxD_E1 | Opened | OLIMEX_Jumpers-FP:SJ | No supported OOMP component family could be inferred. |
| U1 | W25Q16BVSSIG(SOIC-8_208mil) | OLIMEX_IC-FP:SO-8_208mil | No supported OOMP component family could be inferred. |
| U2 | SY8009AAAC(SOT23-5) | OLIMEX_IC-FP:SOT-23-5 | No supported OOMP component family could be inferred. |
| U3 | SY8009AAAC(SOT23-5) | OLIMEX_IC-FP:SOT-23-5 | No supported OOMP component family could be inferred. |
| U4 | ICE40HX1K-VQ100(VQFP100) | OLIMEX_IC-FP:VQFP100_Pitch-0.5mm_Dimensions-16.00x16.00x1.20mm | No supported OOMP component family could be inferred. |
| U5 | K6R4016V1D-TC10(TSOP-44) | OLIMEX_IC-FP:TSOP-44_Pitch-0.80mm_18.80x11.80x1.20mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/OLIMEX/iCE40HX1K-EVB)
