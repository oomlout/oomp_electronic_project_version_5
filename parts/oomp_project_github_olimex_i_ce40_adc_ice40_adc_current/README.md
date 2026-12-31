# ICE40-ADC_Rev_A

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_olimex_i_ce40_adc_ice40_adc_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_olimex_i_ce40_adc_ice40_adc_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **19 of 43 eligible references (44.2%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 40 other references. The PCB contains 52 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3, C4, C14 | 4 | [`electronic_capacitor_0603_22_micro_farad`](https://oom.lt/electronic_capacitor_0603_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C5, C6, C7, C10, C15, C17 | 7 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C11, C16 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R7 | 2 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0402_22_ohm`](https://oom.lt/electronic_resistor_0402_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R10, R12 | 2 | [`electronic_resistor_0402_220_ohm`](https://oom.lt/electronic_resistor_0402_220_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R13 | 1 | [`electronic_resistor_0402_56_ohm`](https://oom.lt/electronic_resistor_0402_56_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C8 | NA(22uF/6.3V/0603) | OLIMEX_RLC-FP:C_0603_5MIL_DWS | The component value could not be normalized into an OOMP ID. |
| C9 | NA(22uF/6.3V/0603) | OLIMEX_RLC-FP:C_0603_5MIL_DWS | The component value could not be normalized into an OOMP ID. |
| C12 | NA(10pF) | OLIMEX_RLC-FP:C_0402_5MIL_DWS | The component value could not be normalized into an OOMP ID. |
| C13 | NA | OLIMEX_RLC-FP:C_0402_5MIL_DWS | The component value could not be normalized into an OOMP ID. |
| GPIO_In1 | IDC34R | OLIMEX_Connectors-FP:IDC34R_PCB | No supported OOMP component family could be inferred. |
| GPIO_Out1 | BH34R | OLIMEX_Connectors-FP:BH34R | No supported OOMP component family could be inferred. |
| L1 | FB0805/600R/2A | OLIMEX_RLC-FP:L_0805_5MIL_DWS | No supported OOMP component family could be inferred. |
| L2 | FB0805/600R/2A | OLIMEX_RLC-FP:L_0805_5MIL_DWS | No supported OOMP component family could be inferred. |
| Q1 | NA(BC817-40(SOT-23)) | OLIMEX_Transistors-FP:SOT23 | Component family was inferred, but package size was not. |
| R2 | NA | OLIMEX_RLC-FP:R_0402_5MIL_DWS | The component value could not be normalized into an OOMP ID. |
| R3 | NA | OLIMEX_RLC-FP:R_0402_5MIL_DWS | The component value could not be normalized into an OOMP ID. |
| R5 | NA(22R) | OLIMEX_RLC-FP:R_0402_5MIL_DWS | The component value could not be normalized into an OOMP ID. |
| R6 | 110R/1% | OLIMEX_RLC-FP:R_0402_5MIL_DWS | The exact normalized component is not present in the OOMP parts directory. |
| R8 | NA | OLIMEX_RLC-FP:R_0402_5MIL_DWS | The component value could not be normalized into an OOMP ID. |
| R9 | 110R/1% | OLIMEX_RLC-FP:R_0402_5MIL_DWS | The exact normalized component is not present in the OOMP parts directory. |
| R11 | 110R/1% | OLIMEX_RLC-FP:R_0402_5MIL_DWS | The exact normalized component is not present in the OOMP parts directory. |
| SEL1 | Soldered | OLIMEX_Jumpers-FP:SJ | No supported OOMP component family could be inferred. |
| SEL2 | Opened | OLIMEX_Jumpers-FP:SJ | No supported OOMP component family could be inferred. |
| SEL3 | Opened | OLIMEX_Jumpers-FP:SJ | No supported OOMP component family could be inferred. |
| SEL4 | Opened | OLIMEX_Jumpers-FP:SJ | No supported OOMP component family could be inferred. |
| SIG_IN1 | BNC-JD11-50-LF | OLIMEX_Connectors-FP:BNC-JD11-50-LF_1-IN_2-GND | No supported OOMP component family could be inferred. |
| SR1 | NA(TLV431BSN1T1G(SOT23-3)) | OLIMEX_IC-FP:SOT-23 | No supported OOMP component family could be inferred. |
| U1 | ADC08100CIMTCX/NOPB(TSSOP-24) | OLIMEX_IC-FP:TSSOP-24_Pitch-0.65mm_7.80x6.40x1.20mm | No supported OOMP component family could be inferred. |
| U2 | SN74ALVC244PWR(TSSOP-20) | OLIMEX_IC-FP:TSSOP20_Pitch-0.65mm_6.6x4.5x1.2mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/OLIMEX/iCE40-ADC)
