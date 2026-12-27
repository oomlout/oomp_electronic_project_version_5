# feather_five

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

OOMP matched **28 of 50 eligible references (56.0%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 0 other references. The PCB contains 50 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2, C3 | 2 | [`electronic_capacitor_0603_12_pico_farad`](https://oom.lt/electronic_capacitor_0603_12_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C14, C16, C19, C20 | 5 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5, C6, C7, C8, C9, C10, C11, C12, C13 | 9 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C18 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R4, R11 | 4 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R8, R10 | 3 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R7 | 2 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9 | 1 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | MBR120 | Diodes_SMD:D_SOD-123 | Component family was inferred, but package size was not. |
| D2 | Yellow | Diodes_SMD:D_0603 | The exact normalized component is not present in the OOMP parts directory. |
| D3 | Red | Diodes_SMD:D_0603 | The exact normalized component is not present in the OOMP parts directory. |
| D4 | D_Small | Diodes_SMD:D_SOT-23_ANK | Component family was inferred, but package size was not. |
| J1 | USB_OTG | fci:Mini-USB-B-OshPark | No supported OOMP component family could be inferred. |
| J2 | CONN_01X02 | Connectors_JST:JST_PH_S2B-PH-SM4-TB_02x2.00mm_Angled | Component family was inferred, but package size was not. |
| J3 | CONN_01X01 | Mounting_Holes:MountingHole_2.7mm_M2.5 | Component family was inferred, but package size was not. |
| J4 | CONN_01X01 | Mounting_Holes:MountingHole_2.7mm_M2.5 | Component family was inferred, but package size was not. |
| J5 | CONN_01X01 | Mounting_Holes:MountingHole_2.7mm_M2.5 | Component family was inferred, but package size was not. |
| J6 | CONN_01X01 | Mounting_Holes:MountingHole_2.7mm_M2.5 | Component family was inferred, but package size was not. |
| J7 | CONN_02X05 | Pin_Headers:Pin_Header_Straight_2x05_Pitch1.27mm_SMD | Component family was inferred, but package size was not. |
| J8 | CONN_02X05 | Pin_Headers:Pin_Header_Straight_2x05_Pitch1.27mm_SMD | Component family was inferred, but package size was not. |
| J9 | FeatherBottom | Pin_Headers:Pin_Header_Straight_1x16_Pitch2.54mm | Component family was inferred, but package size was not. |
| J10 | FeatherTop | Pin_Headers:Pin_Header_Straight_1x12_Pitch2.54mm | Component family was inferred, but package size was not. |
| SW1 | SW_Push | Buttons_Switches_SMD:SW_SPST_KMR2 | No supported OOMP component family could be inferred. |
| U1 | E310-G000 | Housings_DFN_QFN:QFN-48-1EP_7x7mm_Pitch0.5mm | No supported OOMP component family could be inferred. |
| U2 | IS25LPXXX | flash:SOIC-8 | No supported OOMP component family could be inferred. |
| U3 | SPX3819M5-L-3-3/TR | TO_SOT_Packages_SMD:SOT-23-5 | No supported OOMP component family could be inferred. |
| U4 | SPX3819M5-L-1-8/TR | TO_SOT_Packages_SMD:SOT-23-5 | No supported OOMP component family could be inferred. |
| U5 | SAMD21E | Housings_DFN_QFN:QFN-32-1EP_5x5mm_Pitch0.5mm | No supported OOMP component family could be inferred. |
| U6 | MCP73831 | TO_SOT_Packages_SMD:SOT-23-5 | No supported OOMP component family could be inferred. |
| Y1 | Crystal_GND24_Small | Crystals:Crystal_SMD_TXC_7M-4pin_3.2x2.5mm | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Feather-RISC-V-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_feather_risc_v_pcb_feather_five_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [unclassified](../../navigation/board_pattern/unclassified/README.md) / [pcb_only](../../navigation/board_pattern/unclassified/pcb_only/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="feather five modules">](oomp_normalized/presentation/module_square.svg)

[Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Connector](#connector-blocks) | [Indicator](#indicator-blocks) | [Communication](#communication-blocks) | [Input](#input-blocks) | [Unresolved](#unresolved-blocks) | [Battery](#battery-blocks) | [Clock](#clock-blocks)

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_03505a](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_03505a/README.md) | [C10 .1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B2 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_03505a_b2](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_03505a_b2/README.md) | [C11 .1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B3 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_03505a_b3](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_03505a_b3/README.md) | [C12 .1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B4 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_03505a_b4](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_03505a_b4/README.md) | [C13 .1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B5 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_03505a_b5](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_03505a_b5/README.md) | [C14 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |
| [B6 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_03505a_b6](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_03505a_b6/README.md) | [C16 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |
| [B7 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_03505a_b7](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_03505a_b7/README.md) | [C18 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B8 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_03505a_b8](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_03505a_b8/README.md) | [C19 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |
| [B12 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_03505a_b12](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_03505a_b12/README.md) | [C4 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |
| [B14 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_03505a_b14](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_03505a_b14/README.md) | [C6 .1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B16 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_03505a_b16](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_03505a_b16/README.md) | [C8 .1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B17 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_03505a_b17](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_03505a_b17/README.md) | [C9 .1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_03505a](../../navigation/functional_block/analog/capacitor/adafruit/adaf_03505a/README.md) | [C2 12pF](https://oom.lt/electronic_capacitor_0603_12_pico_farad) |
| [B10 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_03505a_b10](../../navigation/functional_block/analog/capacitor/adafruit/adaf_03505a_b10/README.md) | [C20 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |
| [B11 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_03505a_b11](../../navigation/functional_block/analog/capacitor/adafruit/adaf_03505a_b11/README.md) | [C3 12pF](https://oom.lt/electronic_capacitor_0603_12_pico_farad) |
| [B13 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_03505a_b13](../../navigation/functional_block/analog/capacitor/adafruit/adaf_03505a_b13/README.md) | [C5 .1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B15 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_03505a_b15](../../navigation/functional_block/analog/capacitor/adafruit/adaf_03505a_b15/README.md) | [C7 .1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B18 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [adafruit](../../navigation/functional_block/analog/diode/adafruit/README.md) / [adaf_03505a](../../navigation/functional_block/analog/diode/adafruit/adaf_03505a/README.md) | [D1 MBR120](https://oom.lt/electronic_diode_schottky_sod_123) (candidate) |
| [B19 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [adafruit](../../navigation/functional_block/analog/diode/adafruit/README.md) / [adaf_03505a_b19](../../navigation/functional_block/analog/diode/adafruit/adaf_03505a_b19/README.md) | [D2 Yellow](https://oom.lt/electronic_diode_schottky_0603) (candidate) |
| [B20 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [adafruit](../../navigation/functional_block/analog/diode/adafruit/README.md) / [adaf_03505a_b20](../../navigation/functional_block/analog/diode/adafruit/adaf_03505a_b20/README.md) | [D3 Red](https://oom.lt/electronic_diode_schottky_0603) (candidate) |
| [B21 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [adafruit](../../navigation/functional_block/analog/diode/adafruit/README.md) / [adaf_03505a_b21](../../navigation/functional_block/analog/diode/adafruit/adaf_03505a_b21/README.md) | [D4 D_Small](https://oom.lt/electronic_diode_schottky_sot_23) (candidate) |
| [B28 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_03505a](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_03505a/README.md) | [R1 100](https://oom.lt/electronic_resistor_0603_100_ohm) |
| [B29 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_03505a_b29](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_03505a_b29/README.md) | [R10 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B30 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_03505a_b30](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_03505a_b30/README.md) | [R11 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B31 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_03505a_b31](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_03505a_b31/README.md) | [R2 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B32 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_03505a_b32](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_03505a_b32/README.md) | [R3 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B33 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_03505a_b33](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_03505a_b33/README.md) | [R4 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B34 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_03505a](../../navigation/functional_block/analog/resistor/adafruit/adaf_03505a/README.md) | [R5 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B37 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_03505a_b37](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_03505a_b37/README.md) | [R8 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B38 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_03505a_b38](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_03505a_b38/README.md) | [R9 10k](https://oom.lt/electronic_resistor_0805_10000_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [adafruit](../../navigation/functional_block/connector/usb/adafruit/README.md) / [adaf_03505a](../../navigation/functional_block/connector/usb/adafruit/adaf_03505a/README.md) | J1 USB_OTG (unmatched) |
| [B23 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_03505a](../../navigation/functional_block/connector/header/adafruit/adaf_03505a/README.md) | J10 FeatherTop (unmatched) |
| [B25 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_03505a_b25](../../navigation/functional_block/connector/header/adafruit/adaf_03505a_b25/README.md) | J7 CONN_02X05 (unmatched) |
| [B26 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_03505a_b26](../../navigation/functional_block/connector/header/adafruit/adaf_03505a_b26/README.md) | J8 CONN_02X05 (unmatched) |
| [B27 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_03505a_b27](../../navigation/functional_block/connector/header/adafruit/adaf_03505a_b27/README.md) | J9 FeatherBottom (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [adafruit](../../navigation/functional_block/indicator/status/adafruit/README.md) / [adaf_03505a](../../navigation/functional_block/indicator/status/adafruit/adaf_03505a/README.md) | J2 CONN_01X02 (unmatched) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B35 · I2c pullup](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c_pullup](../../navigation/functional_block/communication/i2c_pullup/README.md) / [adafruit](../../navigation/functional_block/communication/i2c_pullup/adafruit/README.md) / [adaf_03505a](../../navigation/functional_block/communication/i2c_pullup/adafruit/adaf_03505a/README.md) | [R6 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |
| [B36 · I2c pullup](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c_pullup](../../navigation/functional_block/communication/i2c_pullup/README.md) / [adafruit](../../navigation/functional_block/communication/i2c_pullup/adafruit/README.md) / [adaf_03505a_b36](../../navigation/functional_block/communication/i2c_pullup/adafruit/adaf_03505a_b36/README.md) | [R7 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B39 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_03505a](../../navigation/functional_block/input/switch/adafruit/adaf_03505a/README.md) | SW1 SW_Push (unmatched) |

### Unresolved blocks

| Circuit and taxonomy | Components |
|---|---|
| [B40 · Device](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [unresolved](../../navigation/functional_block/unresolved/README.md) / [device](../../navigation/functional_block/unresolved/device/README.md) / [adafruit](../../navigation/functional_block/unresolved/device/adafruit/README.md) / [adaf_03505a](../../navigation/functional_block/unresolved/device/adafruit/adaf_03505a/README.md) | U1 E310-G000 (unmatched) |
| [B41 · Device](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B41)<br>[functional_block](../../navigation/functional_block/README.md) / [unresolved](../../navigation/functional_block/unresolved/README.md) / [device](../../navigation/functional_block/unresolved/device/README.md) / [adafruit](../../navigation/functional_block/unresolved/device/adafruit/README.md) / [adaf_03505a_b41](../../navigation/functional_block/unresolved/device/adafruit/adaf_03505a_b41/README.md) | U2 IS25LPXXX (unmatched) |
| [B42 · Device](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B42)<br>[functional_block](../../navigation/functional_block/README.md) / [unresolved](../../navigation/functional_block/unresolved/README.md) / [device](../../navigation/functional_block/unresolved/device/README.md) / [adafruit](../../navigation/functional_block/unresolved/device/adafruit/README.md) / [adaf_03505a_b42](../../navigation/functional_block/unresolved/device/adafruit/adaf_03505a_b42/README.md) | U3 SPX3819M5-L-3-3/TR (unmatched) |
| [B43 · Device](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B43)<br>[functional_block](../../navigation/functional_block/README.md) / [unresolved](../../navigation/functional_block/unresolved/README.md) / [device](../../navigation/functional_block/unresolved/device/README.md) / [adafruit](../../navigation/functional_block/unresolved/device/adafruit/README.md) / [adaf_03505a_b43](../../navigation/functional_block/unresolved/device/adafruit/adaf_03505a_b43/README.md) | U4 SPX3819M5-L-1-8/TR (unmatched) |
| [B44 · Device](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B44)<br>[functional_block](../../navigation/functional_block/README.md) / [unresolved](../../navigation/functional_block/unresolved/README.md) / [device](../../navigation/functional_block/unresolved/device/README.md) / [adafruit](../../navigation/functional_block/unresolved/device/adafruit/README.md) / [adaf_03505a_b44](../../navigation/functional_block/unresolved/device/adafruit/adaf_03505a_b44/README.md) | U5 SAMD21E (unmatched) |

### Battery blocks

| Circuit and taxonomy | Components |
|---|---|
| [B45 · Charger](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B45)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [adafruit](../../navigation/functional_block/battery/charger/adafruit/README.md) / [adaf_03505a](../../navigation/functional_block/battery/charger/adafruit/adaf_03505a/README.md) | U6 MCP73831 (unmatched) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B46 · Crystal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B46)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [adafruit](../../navigation/functional_block/clock/crystal/adafruit/README.md) / [adaf_03505a](../../navigation/functional_block/clock/crystal/adafruit/adaf_03505a/README.md) | Y1 Crystal_GND24_Small (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

No pinned symbol libraries. The scratch FE310 candidate lacks project provenance.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

46 blocks · 231 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Recover provenance-backed library definitions for the missing symbols before export.
<!-- catalogue-blocks:end -->
