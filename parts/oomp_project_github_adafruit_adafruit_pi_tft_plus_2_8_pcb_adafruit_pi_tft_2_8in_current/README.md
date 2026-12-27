# Adafruit PiTFT+ 2.8in

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_pi_tft_plus_2_8_pcb_adafruit_pi_tft_2_8in_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_pi_tft_plus_2_8_pcb_adafruit_pi_tft_2_8in_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **29 of 39 eligible references (74.4%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 52 other references. The PCB contains 48 footprints. The last render placed 22 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C5 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C3, C4 | 3 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1, D2 | 2 | [`electronic_diode_switching_sod_323_onsemi_1n4148ws`](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| Q2 | 1 | [`electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138`](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2, R3, R4 | 4 | [`electronic_resistor_0805_100_ohm`](https://oom.lt/electronic_resistor_0805_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R6, R7 | 2 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R9, R12, R13, R14 | 4 | [`electronic_resistor_0805_3900_ohm`](https://oom.lt/electronic_resistor_0805_3900_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R10, R11 | 2 | [`electronic_resistor_0805_22_ohm`](https://oom.lt/electronic_resistor_0805_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R15, R16, R17, R18 | 4 | [`electronic_resistor_0805_0_ohm`](https://oom.lt/electronic_resistor_0805_0_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$3, U$15, U$16, U$17, U$40 | 5 | [`mechanical_mounting_hole_3_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_3_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC5 | APX803 | SOT23 | No supported OOMP component family could be inferred. |
| JP3 | PINHD-2X20_SMT | 2X20_SMT_MALE | No supported OOMP component family could be inferred. |
| RPI1 | RASPBERRYPI_BPLUS_SHIELD_NODIM | RASPBERRYPI_BPLUS_SHIELD_NODIM | PCB pad count or mounting type conflicts with the inferred part. |
| SW1 | SWITCH_PUSHBUTTONEVQ-PE | TACT_PANA-EVQ | Component family was inferred, but package size was not. |
| SW2 | SWITCH_PUSHBUTTONEVQ-PE | TACT_PANA-EVQ | Component family was inferred, but package size was not. |
| SW3 | SWITCH_PUSHBUTTONEVQ-PE | TACT_PANA-EVQ | Component family was inferred, but package size was not. |
| SW4 | SWITCH_PUSHBUTTONEVQ-PE | TACT_PANA-EVQ | Component family was inferred, but package size was not. |
| U1 | CAT24C32 | SOIC8_150MIL | No supported OOMP component family could be inferred. |
| U2 | STMPE811 | QFN16_3MM | No supported OOMP component family could be inferred. |
| U$2 | DISP_LCD_240X320_50PIN_2.8IN | TFT_2.83IN_240X320_50PIN | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **367 DRC violations** (23 errors and 344 warnings) and **44 unconnected items**. 6 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-PiTFT-Plus-2.8-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2221fd) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_pi_tft_plus_2_8_pcb_adafruit_pi_tft_2_8in_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display_shield](../../navigation/board_pattern/display_shield/README.md) / [raspberry_pi](../../navigation/board_pattern/display_shield/raspberry_pi/README.md) / [adafruit](../../navigation/board_pattern/display_shield/raspberry_pi/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Pi TFT+ 2.8in modules">](oomp_normalized/presentation/module_square.svg)

[Programming](#programming-blocks) | [Drive](#drive-blocks) | [Configuration](#configuration-blocks) | [Display](#display-blocks) | [Analog](#analog-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks) | [Memory](#memory-blocks) | [Power supply](#power-supply-blocks)

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reset monitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2221fd&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [adafruit](../../navigation/functional_block/programming/reset/adafruit/README.md) / [adaf_2221fd](../../navigation/functional_block/programming/reset/adafruit/adaf_2221fd/README.md) | IC5 APX803 (unmatched) · [R6 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

### Drive blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Backlight switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2221fd&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [backlight](../../navigation/functional_block/drive/backlight/README.md) / [adafruit](../../navigation/functional_block/drive/backlight/adafruit/README.md) / [adaf_2221fd](../../navigation/functional_block/drive/backlight/adafruit/adaf_2221fd/README.md) | [Q2 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) · [R9 3.9K](https://oom.lt/electronic_resistor_0805_3900_ohm) · [D1 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) · [D2 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) · WPJ1 SOLDERJUMPERCLOSED (unmatched) |
| [B5 · 100](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2221fd&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [adafruit](../../navigation/functional_block/drive/series_resistor/adafruit/README.md) / [adaf_2221fd](../../navigation/functional_block/drive/series_resistor/adafruit/adaf_2221fd/README.md) | [R1 100](https://oom.lt/electronic_resistor_0805_100_ohm) |
| [B6 · 100](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2221fd&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [adafruit](../../navigation/functional_block/drive/series_resistor/adafruit/README.md) / [adaf_2221fd_b6](../../navigation/functional_block/drive/series_resistor/adafruit/adaf_2221fd_b6/README.md) | [R2 100](https://oom.lt/electronic_resistor_0805_100_ohm) |
| [B7 · 100](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2221fd&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [adafruit](../../navigation/functional_block/drive/series_resistor/adafruit/README.md) / [adaf_2221fd_b7](../../navigation/functional_block/drive/series_resistor/adafruit/adaf_2221fd_b7/README.md) | [R3 100](https://oom.lt/electronic_resistor_0805_100_ohm) |
| [B8 · 100](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2221fd&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [adafruit](../../navigation/functional_block/drive/series_resistor/adafruit/README.md) / [adaf_2221fd_b8](../../navigation/functional_block/drive/series_resistor/adafruit/adaf_2221fd_b8/README.md) | [R4 100](https://oom.lt/electronic_resistor_0805_100_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · EEPROM protect](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2221fd&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [write_protect](../../navigation/functional_block/configuration/write_protect/README.md) / [adafruit](../../navigation/functional_block/configuration/write_protect/adafruit/README.md) / [adaf_2221fd_b3](../../navigation/functional_block/configuration/write_protect/adafruit/adaf_2221fd_b3/README.md) | WPJ0 SOLDERJUMPERCLOSED (unmatched) · [R12 3.9K](https://oom.lt/electronic_resistor_0805_3900_ohm) |
| [B15 · Signal link](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2221fd&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [signal_link](../../navigation/functional_block/configuration/signal_link/README.md) / [adafruit](../../navigation/functional_block/configuration/signal_link/adafruit/README.md) / [adaf_2221fd](../../navigation/functional_block/configuration/signal_link/adafruit/adaf_2221fd/README.md) | [R15 0](https://oom.lt/electronic_resistor_0805_0_ohm) |
| [B16 · Signal link](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2221fd&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [signal_link](../../navigation/functional_block/configuration/signal_link/README.md) / [adafruit](../../navigation/functional_block/configuration/signal_link/adafruit/README.md) / [adaf_2221fd_b16](../../navigation/functional_block/configuration/signal_link/adafruit/adaf_2221fd_b16/README.md) | [R16 0](https://oom.lt/electronic_resistor_0805_0_ohm) |
| [B17 · Signal link](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2221fd&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [signal_link](../../navigation/functional_block/configuration/signal_link/README.md) / [adafruit](../../navigation/functional_block/configuration/signal_link/adafruit/README.md) / [adaf_2221fd_b17](../../navigation/functional_block/configuration/signal_link/adafruit/adaf_2221fd_b17/README.md) | [R17 0](https://oom.lt/electronic_resistor_0805_0_ohm) |
| [B18 · Signal link](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2221fd&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [signal_link](../../navigation/functional_block/configuration/signal_link/README.md) / [adafruit](../../navigation/functional_block/configuration/signal_link/adafruit/README.md) / [adaf_2221fd_b18](../../navigation/functional_block/configuration/signal_link/adafruit/adaf_2221fd_b18/README.md) | [R18 0](https://oom.lt/electronic_resistor_0805_0_ohm) |

### Display blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · LCD panel 240 x 320](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2221fd&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [adafruit](../../navigation/functional_block/display/panel/adafruit/README.md) / [adaf_2221fd](../../navigation/functional_block/display/panel/adafruit/adaf_2221fd/README.md) | U$2 DISP_LCD_240X320_50PIN_2.8IN (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2221fd&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_2221fd](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_2221fd/README.md) | [R7 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B10 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2221fd&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_2221fd_b10](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_2221fd_b10/README.md) | [R13 3.9K](https://oom.lt/electronic_resistor_0805_3900_ohm) |
| [B11 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2221fd&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_2221fd_b11](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_2221fd_b11/README.md) | [R14 3.9K](https://oom.lt/electronic_resistor_0805_3900_ohm) |
| [B12 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2221fd&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_2221fd_b12](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_2221fd_b12/README.md) | R8 DNP (unmatched) |
| [B13 · Series resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2221fd&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [series_resistor](../../navigation/functional_block/analog/series_resistor/README.md) / [adafruit](../../navigation/functional_block/analog/series_resistor/adafruit/README.md) / [adaf_2221fd](../../navigation/functional_block/analog/series_resistor/adafruit/adaf_2221fd/README.md) | [R10 22](https://oom.lt/electronic_resistor_0805_22_ohm) |
| [B14 · Series resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2221fd&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [series_resistor](../../navigation/functional_block/analog/series_resistor/README.md) / [adafruit](../../navigation/functional_block/analog/series_resistor/adafruit/README.md) / [adaf_2221fd_b14](../../navigation/functional_block/analog/series_resistor/adafruit/adaf_2221fd_b14/README.md) | [R11 22](https://oom.lt/electronic_resistor_0805_22_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Pi display and GPIO](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2221fd&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_2221fd](../../navigation/functional_block/connector/header/adafruit/adaf_2221fd/README.md) | JP3 PINHD-2X20_SMT (unmatched) |
| [B20 · Raspberry pi](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2221fd&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [raspberry_pi](../../navigation/functional_block/connector/raspberry_pi/README.md) / [adafruit](../../navigation/functional_block/connector/raspberry_pi/adafruit/README.md) / [adaf_2221fd](../../navigation/functional_block/connector/raspberry_pi/adafruit/adaf_2221fd/README.md) | RPI1 RASPBERRYPI_BPLUS_SHIELD_NODIM (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2221fd&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_6d2da6_b16](../../navigation/functional_block/input/switch/adafruit/adaf_6d2da6_b16/README.md) | SW1 SWITCH_PUSHBUTTONEVQ-PE (unmatched) |
| [B22 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2221fd&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_2221fd](../../navigation/functional_block/input/switch/adafruit/adaf_2221fd/README.md) | SW2 SWITCH_PUSHBUTTONEVQ-PE (unmatched) |
| [B23 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2221fd&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_2221fd_b23](../../navigation/functional_block/input/switch/adafruit/adaf_2221fd_b23/README.md) | SW3 SWITCH_PUSHBUTTONEVQ-PE (unmatched) |
| [B24 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2221fd&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_6d2da6](../../navigation/functional_block/input/switch/adafruit/adaf_6d2da6/README.md) | SW4 SWITCH_PUSHBUTTONEVQ-PE (unmatched) |
| [B25 · Touch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2221fd&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [touch](../../navigation/functional_block/input/touch/README.md) / [adafruit](../../navigation/functional_block/input/touch/adafruit/README.md) / [adaf_2221fd](../../navigation/functional_block/input/touch/adafruit/adaf_2221fd/README.md) | U2 STMPE811 (unmatched) |

### Memory blocks

| Circuit and taxonomy | Components |
|---|---|
| [B26 · Eeprom](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2221fd&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [eeprom](../../navigation/functional_block/memory/eeprom/README.md) / [adafruit](../../navigation/functional_block/memory/eeprom/adafruit/README.md) / [adaf_2221fd](../../navigation/functional_block/memory/eeprom/adafruit/adaf_2221fd/README.md) | U1 CAT24C32 (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B27 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2221fd&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_8702d6](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_8702d6/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B28 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2221fd&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_8702d6](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_8702d6/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B29 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2221fd&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_8702d6](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_8702d6/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B30 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2221fd&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_b7ddcd](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_b7ddcd/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B31 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2221fd&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_f1f7d9_b18_revision_2](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_f1f7d9_b18_revision_2/README.md) | [C5 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U2 and the display share clock and data through R10 and R11 with separate selects. U2 reads STMPE811 on an STMPE610 symbol. Check the touch variant and R15 to R18 links. R8 is DNP. WPJ0 is EEPROM protection and WPJ1 is GPIO18 backlight control.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

31 blocks · 220 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B19) | Pi display and GPIO | TFT_CS and RT_CS select SPI devices. Host SCL, SDA, RXD and TXD pass through alongside button GPIOs. EECLK and EEDATA reach U1. |
<!-- catalogue-blocks:end -->
