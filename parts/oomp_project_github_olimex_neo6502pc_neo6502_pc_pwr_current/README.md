# HARDWARE/Neo6502pc-PWR-rev.B/Neo6502PC-PWR_Rev_B

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_olimex_neo6502pc_neo6502_pc_pwr_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_olimex_neo6502pc_neo6502_pc_pwr_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **23 of 69 eligible references (33.3%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 77 other references. The PCB contains 87 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C12 | 2 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C5, C6, C8, C10 | 5 | [`electronic_capacitor_0603_22_micro_farad`](https://oom.lt/electronic_capacitor_0603_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| CHARGING1 | 1 | [`electronic_led_0603_yellow`](https://oom.lt/electronic_led_0603_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| PWR_LED1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R3 | 2 | [`electronic_resistor_0402_2200_ohm`](https://oom.lt/electronic_resistor_0402_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R4, R15, R17 | 4 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R6 | 2 | [`electronic_resistor_0402_5100_ohm`](https://oom.lt/electronic_resistor_0402_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9, R11 | 2 | [`electronic_resistor_0402_220000_ohm`](https://oom.lt/electronic_resistor_0402_220000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R10 | 1 | [`electronic_resistor_0402_49900_ohm`](https://oom.lt/electronic_resistor_0402_49900_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R12, R13 | 2 | [`electronic_resistor_0402_470000_ohm`](https://oom.lt/electronic_resistor_0402_470000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R14 | 1 | [`electronic_resistor_0402_150000_ohm`](https://oom.lt/electronic_resistor_0402_150000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| +3.3V1 | TESTPAD | OLIMEX_Other-FP:TEST_PAD40x70_SQUARE | No supported OOMP component family could be inferred. |
| +5V1 | TESTPAD | OLIMEX_Other-FP:TEST_PAD40x70_SQUARE | No supported OOMP component family could be inferred. |
| +5V_USB1 | TESTPAD | OLIMEX_Other-FP:TEST_PAD40x70_SQUARE | No supported OOMP component family could be inferred. |
| BAT1 | PH2.0-2PWB | OLIMEX_Connectors-FP:PH2.0-2PWB | No supported OOMP component family could be inferred. |
| C3 | NA(22uF/6.3V/20%/X5R/C0603) | OLIMEX_RLC-FP:C_0603_5MIL_DWS | The component value could not be normalized into an OOMP ID. |
| C4 | NA(22uF/6.3V/20%/X5R/C0603) | OLIMEX_RLC-FP:C_0603_5MIL_DWS | The component value could not be normalized into an OOMP ID. |
| C7 | NA(120pF/50V/5%/C0G/C0402) | OLIMEX_RLC-FP:C_0402_5MIL_DWS | The component value could not be normalized into an OOMP ID. |
| C9 | NA(22uF/6.3V/20%/X5R/C0603) | OLIMEX_RLC-FP:C_0603_5MIL_DWS | The component value could not be normalized into an OOMP ID. |
| C11 | NA(22uF/6.3V/20%/X5R/C0603) | OLIMEX_RLC-FP:C_0603_5MIL_DWS | The component value could not be normalized into an OOMP ID. |
| D1 | NA(1N5822/SS34/SMA) | OLIMEX_Diodes-FP:SMA-KA | Component family was inferred, but package size was not. |
| D2 | 1N5822/SS34/SMA | OLIMEX_Diodes-FP:SMA-KA | Component family was inferred, but package size was not. |
| D3 | 1N5822/SS34/SMA | OLIMEX_Diodes-FP:SMA-KA | Component family was inferred, but package size was not. |
| D4 | 1N5822/SS34/SMA | OLIMEX_Diodes-FP:SMA-KA | Component family was inferred, but package size was not. |
| EXT1 | B-V-14-LF | OLIMEX_Connectors-FP:GBH-254-SMT-14 | No supported OOMP component family could be inferred. |
| FET1 | WPM2015-3/TR | OLIMEX_Transistors-FP:SOT23 | Component family was inferred, but package size was not. |
| GND1 | TESTPAD | OLIMEX_Other-FP:TEST_PAD40x70_SQUARE | No supported OOMP component family could be inferred. |
| GND2 | TESTPAD | OLIMEX_Other-FP:TEST_PAD40x70_SQUARE | No supported OOMP component family could be inferred. |
| L1 | 2.2uH/3A/YS75/7x8 | OLIMEX_RLC-FP:YS75_7X8MM | No supported OOMP component family could be inferred. |
| L2 | 1.0uH/2.5A/DCR=30mR/20%/3.00x3.00x1.50mm/CD32(SWPA3015S1R0MT) | OLIMEX_RLC-FP:CD32 | No supported OOMP component family could be inferred. |
| MH1 | Mounting_Hole_NPTH | OLIMEX_Other-FP:Mounting_Hole_Drill-3.3mm_Clerance-7mm | Component family was inferred, but package size was not. |
| MH2 | Mounting_Hole_NPTH | OLIMEX_Other-FP:Mounting_Hole_Drill-3.3mm_Clerance-7mm | Component family was inferred, but package size was not. |
| MH3 | Mounting_Hole_NPTH | OLIMEX_Other-FP:Mounting_Hole_Drill-3.3mm_Clerance-7mm | Component family was inferred, but package size was not. |
| MH4 | Mounting_Hole_NPTH | OLIMEX_Other-FP:Mounting_Hole_Drill-3.3mm_Clerance-7mm | Component family was inferred, but package size was not. |
| PGM/DBG1 | NA(HN1x2) | OLIMEX_Connectors-FP:HN1x2 | No supported OOMP component family could be inferred. |
| pUEXT1 | SH1.0-10P-90D | OLIMEX_Connectors-FP:SM10B-SRSS-TB | No supported OOMP component family could be inferred. |
| PWR_In/Out1 | PH2.0-3PWB | OLIMEX_Connectors-FP:PH2.0-3PWB | No supported OOMP component family could be inferred. |
| PWR_OFF/ON1 | SS-12D11G5 | OLIMEX_Buttons-FP:SS-12D11G5 | No supported OOMP component family could be inferred. |
| R7 | 8.25k/1%/R0402 | OLIMEX_RLC-FP:R_0402_5MIL_DWS | The exact normalized component is not present in the OOMP parts directory. |
| R8 | 1.05k/1%/R0402 | OLIMEX_RLC-FP:R_0402_5MIL_DWS | The exact normalized component is not present in the OOMP parts directory. |
| R16 | NA(10k/R0402) | OLIMEX_RLC-FP:R_0402_5MIL_DWS | The component value could not be normalized into an OOMP ID. |
| Sign_Antistatic | Sign_Antistatic | OLIMEX_Signs-FP:Sign_Antistatic | No supported OOMP component family could be inferred. |
| Sign_CE | CE_Sign | OLIMEX_Signs-FP:CE_Sign | No supported OOMP component family could be inferred. |
| Sign_PB-Free | Sign_PB-Free | OLIMEX_Signs-FP:Sign_PB-Free | No supported OOMP component family could be inferred. |
| Sign_RecycleBin | Sign_RecycleBin | OLIMEX_Signs-FP:Sign_RecycleBin_1 | No supported OOMP component family could be inferred. |
| Sign_RoHS | Sign_RoHS | OLIMEX_Signs-FP:Sign_RoHS_1 | No supported OOMP component family could be inferred. |
| U1 | BL4054B-42TPRN(SOT23-5) | OLIMEX_IC-FP:SOT-23-5 | No supported OOMP component family could be inferred. |
| U2 | CH32V003F4P6(TSSOP20) | OLIMEX_IC-FP:TSSOP20_Pitch-0.65mm_6.6x4.5x1.2mm | No supported OOMP component family could be inferred. |
| U3 | TPS62A02ADRLR(SOT-563-6) | OLIMEX_Regulators-FP:SOT-563-6 | No supported OOMP component family could be inferred. |
| U4 | MT3608(SOT23-6) | OLIMEX_Regulators-FP:SOT23-6 | No supported OOMP component family could be inferred. |
| UEXT1 | P-B-V-10-LF | OLIMEX_Connectors-FP:GBH-254-SMT-10 | No supported OOMP component family could be inferred. |
| UEXT2 | P-B-V-10-LF | OLIMEX_Connectors-FP:GBH-254-SMT-10 | No supported OOMP component family could be inferred. |
| UEXT3 | P-B-V-10-LF | OLIMEX_Connectors-FP:GBH-254-SMT-10 | No supported OOMP component family could be inferred. |
| UEXT4 | P-B-V-10-LF | OLIMEX_Connectors-FP:GBH-254-SMT-10 | No supported OOMP component family could be inferred. |
| USB-PWR_In1 | USB-C-16P-F(A40-00119-A52-12) | OLIMEX_Connectors-FP:USB2.0_TYPE-C(A40-00119-A52-12)_Paste | Component family was inferred, but package size was not. |
| VBAT1 | TESTPAD | OLIMEX_Other-FP:TEST_PAD40x70_SQUARE | No supported OOMP component family could be inferred. |
| VBUS1 | TESTPAD | OLIMEX_Other-FP:TEST_PAD40x70_SQUARE | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/OLIMEX/Neo6502pc)
