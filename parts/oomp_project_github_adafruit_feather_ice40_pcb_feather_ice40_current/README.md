# feather_ice40

[OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## Component matching

OOMP matched **22 of 43 eligible references (51.2%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 0 other references. The PCB contains 43 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C4, C5, C8 | 5 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6, C14, C16, C19, C20 | 5 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C7, C18 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R3 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R8, R10 | 3 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R7 | 2 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9 | 1 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | MBR120 | Diodes_SMD:D_SOD-123 | Component family was inferred, but package size was not. |
| D2 | Yellow | Diodes_SMD:D_0603 | The exact normalized component is not present in the OOMP parts directory. |
| D3 | Red | Diodes_SMD:D_0603 | The exact normalized component is not present in the OOMP parts directory. |
| D4 | Neopixel_THT | LEDs:LED_WS2812B-PLCC4 | Component family was inferred, but package size was not. |
| J1 | USB_OTG | fci:Mini-USB-B-OshPark | No supported OOMP component family could be inferred. |
| J2 | CONN_01X02 | Connectors_JST:JST_PH_S2B-PH-SM4-TB_02x2.00mm_Angled | Component family was inferred, but package size was not. |
| J3 | CONN_01X01 | Mounting_Holes:MountingHole_2.7mm_M2.5 | Component family was inferred, but package size was not. |
| J4 | CONN_01X01 | Mounting_Holes:MountingHole_2.7mm_M2.5 | Component family was inferred, but package size was not. |
| J5 | CONN_01X01 | Mounting_Holes:MountingHole_2.7mm_M2.5 | Component family was inferred, but package size was not. |
| J6 | CONN_01X01 | Mounting_Holes:MountingHole_2.7mm_M2.5 | Component family was inferred, but package size was not. |
| J7 | CONN_02X05 | Pin_Headers:Pin_Header_Straight_2x05_Pitch1.27mm_SMD | Component family was inferred, but package size was not. |
| J8 | Conn_01x04 | Pin_Headers:Pin_Header_Straight_1x04_Pitch2.54mm | Component family was inferred, but package size was not. |
| J9 | FeatherBottom | Pin_Headers:Pin_Header_Straight_1x16_Pitch2.54mm | Component family was inferred, but package size was not. |
| J10 | FeatherTop | Pin_Headers:Pin_Header_Straight_1x12_Pitch2.54mm | Component family was inferred, but package size was not. |
| SW1 | SW_SPST | Buttons_Switches_SMD:SW_SPST_KMR2 | No supported OOMP component family could be inferred. |
| U1 | ICE40UP5K-SG48 | Housings_DFN_QFN:QFN-48-1EP_7x7mm_Pitch0.5mm | No supported OOMP component family could be inferred. |
| U2 | IS25LPXXX | Housings_SOIC:SOIC-8_3.9x4.9mm_Pitch1.27mm | No supported OOMP component family could be inferred. |
| U3 | SPX3819M5-L-3-3/TR | TO_SOT_Packages_SMD:SOT-23-5 | No supported OOMP component family could be inferred. |
| U4 | SPX3819M5-L-1-2/TR | TO_SOT_Packages_SMD:SOT-23-5 | No supported OOMP component family could be inferred. |
| U5 | SAMD21E | Housings_DFN_QFN:QFN-32-1EP_5x5mm_Pitch0.5mm | No supported OOMP component family could be inferred. |
| U6 | MCP73831 | TO_SOT_Packages_SMD:SOT-23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Feather-ICE40-PCB)


<!-- catalogue-blocks:start -->
## Functional blocks

The original root has no child links to fpga.sch. Preserve the latter separately. Candidate libraries lack project provenance.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

37 blocks · 211 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Recover provenance-backed library definitions for the missing symbols before export.
<!-- catalogue-blocks:end -->
