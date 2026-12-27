# Adafruit OLED 128x32 Mono I2C

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_128x32_i2_c_oled_breakout_pcb_adafruit_oled_128x32_mono_i2_c_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_128x32_i2_c_oled_breakout_pcb_adafruit_oled_128x32_mono_i2_c_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

[![Studio render of the populated PCB](oomp_normalized/presentation/previews/pcb_studio.webp)](oomp_normalized/presentation/images/pcb_studio.png)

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

| KiCad populated view | Isometric view |
| :---: | :---: |
| [![KiCad populated view](oomp_normalized/presentation/previews/pcb_3d_populated.webp)](oomp_normalized/presentation/images/pcb_3d_populated.png) | [![Isometric view](oomp_normalized/presentation/previews/pcb_isometric.webp)](oomp_normalized/presentation/images/pcb_isometric.png) |

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels | Back pin labels |
| :---: | :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) | ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **17 of 19 eligible references (89.5%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 20 other references. The PCB contains 26 footprints. The last render placed 16 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4 | 4 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C5, C6, C7 | 3 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | [`electronic_diode_switching_sod_323_onsemi_1n4148ws`](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| Q1, Q2 | 2 | [`electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138`](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3 | 1 | [`electronic_resistor_0805_390000_ohm`](https://oom.lt/electronic_resistor_0805_390000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4, R5, R7, R8, R9 | 5 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| LCD1 | DISP_OLED_UG-2832HSWEG02 | UG-2832HSWEG02_WRAPUNDER | Component family was inferred, but package size was not. |
| U1 | RT9193 | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **97 DRC violations** (2 errors and 95 warnings) and **5 unconnected items**. 2 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-128x32-I2C-OLED-Breakout-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e519ca) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_128x32_i2_c_oled_breakout_pcb_adafruit_oled_128x32_mono_i2_c_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display_breakout](../../navigation/board_pattern/display_breakout/README.md) / [adafruit](../../navigation/board_pattern/display_breakout/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit OLED 128x32 Mono I2 C modules">](oomp_normalized/presentation/module_square.svg)

[Display](#display-blocks) | [Control](#control-blocks) | [Level translation](#level-translation-blocks) | [Power supply](#power-supply-blocks) | [Connector](#connector-blocks)

### Display blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · OLED and bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e519ca&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [oled](../../navigation/functional_block/display/panel/oled/README.md) / [adafruit](../../navigation/functional_block/display/panel/oled/adafruit/README.md) / [adaf_e519ca](../../navigation/functional_block/display/panel/oled/adafruit/adaf_e519ca/README.md) | LCD1 DISP_OLED_UG-2832HSWEG02 (unmatched) · [C1 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C2 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C5 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C6 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [R3 390K](https://oom.lt/electronic_resistor_0805_390000_ohm) |

### Control blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · OLED reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e519ca&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [control](../../navigation/functional_block/control/README.md) / [reset](../../navigation/functional_block/control/reset/README.md) / [adafruit](../../navigation/functional_block/control/reset/adafruit/README.md) / [adaf_e519ca](../../navigation/functional_block/control/reset/adafruit/adaf_e519ca/README.md) | [D1 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) · [R5 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Bus translation](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e519ca&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [bus_channel](../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) / [adafruit](../../navigation/functional_block/level_translation/mosfet/bus_channel/adafruit/README.md) / [adaf_e519ca](../../navigation/functional_block/level_translation/mosfet/bus_channel/adafruit/adaf_e519ca/README.md) | [Q1 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) · [R4 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) · [R8 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B4 · Bus translation](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e519ca&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [bus_channel](../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) / [adafruit](../../navigation/functional_block/level_translation/mosfet/bus_channel/adafruit/README.md) / [adaf_e519ca_b4](../../navigation/functional_block/level_translation/mosfet/bus_channel/adafruit/adaf_e519ca_b4/README.md) | [Q2 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) · [R7 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) · [R9 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · RT9193](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e519ca&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [rt9193](../../navigation/functional_block/power_supply/linear_regulator/rt9193/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/rt9193/adafruit/README.md) / [adaf_e519ca](../../navigation/functional_block/power_supply/linear_regulator/rt9193/adafruit/adaf_e519ca/README.md) | U1 RT9193 (unmatched) · [C7 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C4 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |
| [B7 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e519ca&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_e519ca](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_e519ca/README.md) | [C3 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · OLED bus and reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e519ca&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_e519ca](../../navigation/functional_block/connector/header/adafruit/adaf_e519ca/README.md) | [JP1 HEADER-1X670MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

D1 cathode reaches RES_5.0V. Q1 and Q2 translate SDA and SCL. LCD1.6 is a VBREF singleton from a power pin. Diode suffixes unverified.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

7 blocks · 59 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B6) | OLED bus and reset | Pins 5 and 6 carry SCL and SDA through Q2 and Q1. Pin 4 reaches D1. |
<!-- catalogue-blocks:end -->
