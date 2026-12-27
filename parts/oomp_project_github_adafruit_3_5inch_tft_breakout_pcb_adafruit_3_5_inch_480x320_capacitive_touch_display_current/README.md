# Adafruit 3.5 inch 480x320 Capacitive Touch Display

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

OOMP matched **34 of 43 eligible references (79.1%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 152 other references. The PCB contains 143 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C5, C16 | 5 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C6, C7, C18 | 4 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C20 | 1 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D4 | 1 | [`electronic_diode_switching_sod_323_onsemi_1n4148ws`](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_20_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q2, Q3 | 2 | [`electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138`](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_8_2_ohm`](https://oom.lt/electronic_resistor_0603_8_2_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R4, R5, R6, R8, R9, R11, R12, R13, R14, R15, R16 | 13 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U4 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$7, U$15, U$16, U$17 | 4 | [`mechanical_mounting_hole_3_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_3_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D2 | MBR0540 | SOD-123 | Component family was inferred, but package size was not. |
| IC4 | APX803-SAG | SOT23 | No supported OOMP component family could be inferred. |
| L1 | 6.8uH inductor | INDUCTOR_5X5MM_NR5040_NOTHERMALS | No supported OOMP component family could be inferred. |
| U1 | 74LVC245 | TSSOP20 | No supported OOMP component family could be inferred. |
| U2 | 74LVC245 | TSSOP20 | No supported OOMP component family could be inferred. |
| U3 | tps61169 | SC70-5 | No supported OOMP component family could be inferred. |
| X1 | EYE_SPI_DISPLAY_FLIP | EYE_SPI_DISPLAY_BOTCONTACT | No supported OOMP component family could be inferred. |
| X2 | DISP_LCD_3.5IN_320X480CTP_50PIN | TFT_3.5IN_320X480_50PIN | No supported OOMP component family could be inferred. |
| X3 | MICROSD | MICROSD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/3.5inch-TFT-Breakout-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=295755) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_3_5inch_tft_breakout_pcb_adafruit_3_5_inch_480x320_capacitive_touch_display_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display](../../navigation/board_pattern/display/README.md) / [parallel](../../navigation/board_pattern/display/parallel/README.md) / [adafruit](../../navigation/board_pattern/display/parallel/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit 3.5 inch 480x320 Capacitive Touch Display modules">](oomp_normalized/presentation/module_square.svg)

[Display](#display-blocks) | [Level translation](#level-translation-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Memory](#memory-blocks) | [Programming](#programming-blocks)

### Display blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · LED supply](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=295755&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [backlight](../../navigation/functional_block/display/backlight/README.md) / [adafruit](../../navigation/functional_block/display/backlight/adafruit/README.md) / [adaf_295755](../../navigation/functional_block/display/backlight/adafruit/adaf_295755/README.md) | U3 tps61169 (unmatched) · L1 6.8uH inductor (unmatched) · [D2 MBR0540](https://oom.lt/electronic_diode_schottky_sod_123) (candidate) · [C20 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [R1 8.2 ohm](https://oom.lt/electronic_resistor_0603_8_2_ohm) · [C18 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [D4 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) · [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B4 · LCD panel 320 x 480](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=295755&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [adafruit](../../navigation/functional_block/display/panel/adafruit/README.md) / [adaf_295755](../../navigation/functional_block/display/panel/adafruit/adaf_295755/README.md) | X2 DISP_LCD_3.5IN_320X480CTP_50PIN (unmatched) |

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Bus translation](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=295755&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [bus_channel](../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) / [adafruit](../../navigation/functional_block/level_translation/mosfet/bus_channel/adafruit/README.md) / [adaf_295755](../../navigation/functional_block/level_translation/mosfet/bus_channel/adafruit/adaf_295755/README.md) | [Q2 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) · [R13 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R16 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B3 · Bus translation](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=295755&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [bus_channel](../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) / [adafruit](../../navigation/functional_block/level_translation/mosfet/bus_channel/adafruit/README.md) / [adaf_295755_b3](../../navigation/functional_block/level_translation/mosfet/bus_channel/adafruit/adaf_295755_b3/README.md) | [Q3 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) · [R14 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R15 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B18 · 74lvc245](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=295755&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [74lvc245](../../navigation/functional_block/level_translation/integrated/74lvc245/README.md) / [adafruit](../../navigation/functional_block/level_translation/integrated/74lvc245/adafruit/README.md) / [adaf_295755](../../navigation/functional_block/level_translation/integrated/74lvc245/adafruit/adaf_295755/README.md) | U1 74LVC245 (unmatched) |
| [B19 · 74lvc245](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=295755&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [74lvc245](../../navigation/functional_block/level_translation/integrated/74lvc245/README.md) / [adafruit](../../navigation/functional_block/level_translation/integrated/74lvc245/adafruit/README.md) / [adaf_295755_b19](../../navigation/functional_block/level_translation/integrated/74lvc245/adafruit/adaf_295755_b19/README.md) | U2 74LVC245 (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · AP2112K-3.3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=295755&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/adafruit/README.md) / [adaf_295755](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/adafruit/adaf_295755/README.md) | [U4 AP2112K-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) · [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C5 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B21 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=295755&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_295755](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_295755/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B22 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=295755&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_295755_b22](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_295755_b22/README.md) | [C6 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B23 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=295755&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_295755_b23](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_295755_b23/README.md) | [C7 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B24 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=295755&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_295755_b24](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_295755_b24/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B25 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=295755&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_295755_b25](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_295755_b25/README.md) | [C16 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B26 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=295755&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_295755_b26](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_295755_b26/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=295755&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_295755](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_295755/README.md) | [R11 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B7 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=295755&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_295755_b7](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_295755_b7/README.md) | [R12 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B8 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=295755&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_295755_b8](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_295755_b8/README.md) | [R3 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B9 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=295755&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_295755_b9](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_295755_b9/README.md) | [R4 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B10 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=295755&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_295755_b10](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_295755_b10/README.md) | [R5 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B11 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=295755&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_295755_b11](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_295755_b11/README.md) | [R6 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B12 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=295755&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_295755_b12](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_295755_b12/README.md) | [R8 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B13 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=295755&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_295755_b13](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_295755_b13/README.md) | [R9 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=295755&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_295755](../../navigation/functional_block/configuration/strap/adafruit/adaf_295755/README.md) | SJ3 SOLDERJUMPER (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Flex](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=295755&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [flex](../../navigation/functional_block/connector/flex/README.md) / [adafruit](../../navigation/functional_block/connector/flex/adafruit/README.md) / [adaf_295755](../../navigation/functional_block/connector/flex/adafruit/adaf_295755/README.md) | X1 EYE_SPI_DISPLAY_FLIP (unmatched) |
| [B16 · Parallel TFT](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=295755&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_295755](../../navigation/functional_block/connector/header/adafruit/adaf_295755/README.md) | [JP1 HEADER-1X20ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) |
| [B17 · Serial TFT](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=295755&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_295755_b17](../../navigation/functional_block/connector/header/adafruit/adaf_295755_b17/README.md) | [JP2 HEADER-1X20ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) |

### Memory blocks

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Removable](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=295755&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [adafruit](../../navigation/functional_block/memory/removable/adafruit/README.md) / [adaf_295755](../../navigation/functional_block/memory/removable/adafruit/adaf_295755/README.md) | X3 MICROSD (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B27 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=295755&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [adafruit](../../navigation/functional_block/programming/reset/adafruit/README.md) / [adaf_295755](../../navigation/functional_block/programming/reset/adafruit/adaf_295755/README.md) | IC4 APX803-SAG (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U1 handles LCD data, U2 handles control and SD. X3 SCLK shares LCD_WR. SJ3 can pull IM2 low.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

27 blocks · 236 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Check the SOT23 reset device. IC4 is marked APX803-SAG on an AXP083-SAG symbol.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B16) | Parallel TFT | LCD_DATA0 to 7 cross U1. RD also controls direction. Touch SCL and SDA cross Q2 and Q3. IRQ is direct. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B17) | Serial TFT | LCD_WR provides the shared SD clock. SDI passes U2, SDO is direct. Separate chip selects and touch SCL, SDA and IRQ. |
<!-- catalogue-blocks:end -->
