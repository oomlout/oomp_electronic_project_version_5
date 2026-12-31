# Hardware/POEv3 hardware revision A/POEv3_Rev_A

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_olimex_poev3_poev3_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_olimex_poev3_poev3_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Back pin labels |
| :---: |
| ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **4 of 33 eligible references (12.1%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 27 other references. The PCB contains 44 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C4 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5 | 1 | [`electronic_capacitor_0402_12_pico_farad`](https://oom.lt/electronic_capacitor_0402_12_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8 | 1 | [`electronic_resistor_0402_4_7_ohm`](https://oom.lt/electronic_resistor_0402_4_7_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C2 | 100uF/63V/20%/Low_ESR/RM5/10x13MM | OLIMEX_RLC-FP:CPOL-RM5mm_10.0x16.0mm_PTH | Component family was inferred, but package size was not. |
| C3 | NA(220pF/100V/C0603) | OLIMEX_RLC-FP:C_0603_5MIL_DWS | The component value could not be normalized into an OOMP ID. |
| C6 | 470uF/16V/20%/LOW_ESR/RM3.5/8x12MM | OLIMEX_RLC-FP:CPOL-RM3.5mm_8.0x11.5mm_PTH | Component family was inferred, but package size was not. |
| Cable-PoE1 | CABLE-PH2-4-60-R | OLIMEX_Dummies-FP:Cable-IDC | Component family was inferred, but package size was not. |
| Class4_EN1 | Closed | OLIMEX_Jumpers-FP:SJ_Closed | Component family was inferred, but package size was not. |
| D1 | SMAJ58A/SMA | OLIMEX_Diodes-FP:SMA-KA | Component family was inferred, but package size was not. |
| D2 | SS510/100V/5A/0.85V/DO214AB(SMC) | OLIMEX_Diodes-FP:DO214AB(SMC)_1(K)-2(A) | Component family was inferred, but package size was not. |
| L1 | 33uH/2.1A/DCR=0.1R/20%/DBS135(PD3316MT330) | OLIMEX_RLC-FP:HSMRH129_12.0x12.5x9.5(max) | No supported OOMP component family could be inferred. |
| MH1 | Mounting_Hole_NPTH | OLIMEX_Other-FP:Mounting_Hole_Drill-3.3mm_Clerance-7mm | Component family was inferred, but package size was not. |
| MH2 | Mounting_Hole_NPTH | OLIMEX_Other-FP:Mounting_Hole_Drill-3.3mm_Clerance-7mm | Component family was inferred, but package size was not. |
| MH3 | Mounting_Hole_NPTH | OLIMEX_Other-FP:Mounting_Hole_Drill-3.3mm_Clerance-7mm | Component family was inferred, but package size was not. |
| MH4 | Mounting_Hole_NPTH | OLIMEX_Other-FP:Mounting_Hole_Drill-3.3mm_Clerance-7mm | Component family was inferred, but package size was not. |
| POE_PWR1 | PH2.0-4AT | OLIMEX_Connectors-FP:PH2.0-4PLB | No supported OOMP component family could be inferred. |
| R1 | 24.9k/1%/R0402 | OLIMEX_RLC-FP:R_0402_5MIL_DWS | The exact normalized component is not present in the OOMP parts directory. |
| R2 | 1.27k/1%/62.5mW/R0402 | OLIMEX_RLC-FP:R_0402_5MIL_DWS | The exact normalized component is not present in the OOMP parts directory. |
| R3 | 66.5R/1%/125mW/R0805 | OLIMEX_RLC-FP:R_0805_5MIL_DWS | The exact normalized component is not present in the OOMP parts directory. |
| R4 | 9.1k/1W/R2512 | OLIMEX_RLC-FP:R_2512_MM_DWS | The exact normalized component is not present in the OOMP parts directory. |
| R5 | 9.1k/1W/R2512 | OLIMEX_RLC-FP:R_2512_MM_DWS | The exact normalized component is not present in the OOMP parts directory. |
| R6 | 0.03R/1%/R1206 | OLIMEX_RLC-FP:R_1206_5MIL_DWS | The exact normalized component is not present in the OOMP parts directory. |
| R7 | 0.03R/1%/R1206 | OLIMEX_RLC-FP:R_1206_5MIL_DWS | The exact normalized component is not present in the OOMP parts directory. |
| R9 | NA(22R/R0603) | OLIMEX_RLC-FP:R_0603_5MIL_DWS | The component value could not be normalized into an OOMP ID. |
| R10 | 5.23k/1%/R0402 | OLIMEX_RLC-FP:R_0402_5MIL_DWS | The exact normalized component is not present in the OOMP parts directory. |
| R11 | 30.1k/1%/R0402 | OLIMEX_RLC-FP:R_0402_5MIL_DWS | The exact normalized component is not present in the OOMP parts directory. |
| Sign_Antistatic_150 | Sign_Antistatic_150 | OLIMEX_Signs-FP:Sign_Antistatic_150 | No supported OOMP component family could be inferred. |
| Sign_CE | CE_Sign | OLIMEX_Signs-FP:CE_Sign | No supported OOMP component family could be inferred. |
| Sign_PB-Free | Sign_PB-Free | OLIMEX_Signs-FP:Sign_PB-Free | No supported OOMP component family could be inferred. |
| Sign_RecycleBin_1 | Sign_RecycleBin_1 | OLIMEX_Signs-FP:Sign_RecycleBin_1 | No supported OOMP component family could be inferred. |
| U1 | TPS2378DDAR(HSOIC-8) | OLIMEX_Regulators-FP:ESOIC-8 | No supported OOMP component family could be inferred. |
| U2 | TX4138(ESOIC-8) | OLIMEX_Regulators-FP:ESOIC-8 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/OLIMEX/POEv3)
