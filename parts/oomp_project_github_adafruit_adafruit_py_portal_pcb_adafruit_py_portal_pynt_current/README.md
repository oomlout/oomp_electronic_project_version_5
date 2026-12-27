# Adafruit PyPortal Pynt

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

OOMP matched **44 of 68 eligible references (64.7%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 41 other references. The PCB contains 79 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C10, C11, C12, C14, C15, C16, C17, C19 | 9 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3, C5, C6, C7, C8, C13, C18, C20, C21, C22, C23, C24 | 13 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C9 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| L0 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q4 | 1 | [`electronic_transistor_sot_363_6_mosfet_n_channel_dual`](https://oom.lt/electronic_transistor_sot_363_6_mosfet_n_channel_dual) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R10, R11, R12 | 4 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R8, R9, R15, R18, R19, R20 | 7 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R21, R22 | 2 | [`electronic_resistor_0603_47000_ohm`](https://oom.lt/electronic_resistor_0603_47000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U1 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$7, U$15, U$16, U$17 | 4 | [`mechanical_mounting_hole_3_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_3_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CON1 | CON_MOLEX_2P | 53398-0271 | No supported OOMP component family could be inferred. |
| D1 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| D2 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| I2C0 | JST PH 4 | JSTPH4 | No supported OOMP component family could be inferred. |
| IC1 | 74AHC1G125 | SOT23-5L | No supported OOMP component family could be inferred. |
| IC2 | PAM8301 | SOT23-6 | No supported OOMP component family could be inferred. |
| IC3 | ATECCX08 | SOIC8_150MIL | No supported OOMP component family could be inferred. |
| LED1 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| NEOPIX0 | JST PH 3 | JSTPH3 | No supported OOMP component family could be inferred. |
| PTC1 | 500mA | 1206 | No supported OOMP component family could be inferred. |
| Q1 | MMBT2222 | SOT23-BEC | Component family was inferred, but package size was not. |
| R4 | 10K | RESPACK_4X0603 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| R13 | 100 | RESPACK_4X0603 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| RESET0 | EVQQ 6mm | EVQ-Q2_SMALLER | PCB pad count or mounting type conflicts with the inferred part. |
| SENSE0 | JST PH 3 | JSTPH3 | No supported OOMP component family could be inferred. |
| SP1 | 7.5mm SPK | BUZZER_SMT_7.5MM | No supported OOMP component family could be inferred. |
| U2 | GD25Q64 | SOIC8_208MIL | No supported OOMP component family could be inferred. |
| U3 | NINA-W102 | ARDUINO-UCS&SOCS_NINA-W1X | No supported OOMP component family could be inferred. |
| U4 | ALS-PT21 | ALS-PT26-21C | No supported OOMP component family could be inferred. |
| U$2 | ATSAMD51J20 | PQFN64-1 | No supported OOMP component family could be inferred. |
| U$55 | DISP_LCD_240X320_50PIN-2.4IN | TFT_2.4IN_240X320_50PIN | No supported OOMP component family could be inferred. |
| X1 | microSD | MICROSD | No supported OOMP component family could be inferred. |
| X3 | 2x5 0.05" SWD | 2X05_1.27MM_SMT | No supported OOMP component family could be inferred. |
| X4 | microUSB | 4UCONN_20329_NARROW | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-PyPortal-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_py_portal_pcb_adafruit_py_portal_pynt_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display_controller](../../navigation/board_pattern/display_controller/README.md) / [adafruit](../../navigation/board_pattern/display_controller/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Py Portal Pynt modules">](oomp_normalized/presentation/module_square.svg)

[Display](#display-blocks) | [Configuration](#configuration-blocks) | [Indicator](#indicator-blocks) | [Level translation](#level-translation-blocks) | [Controller](#controller-blocks) | [Power supply](#power-supply-blocks) | [Sensor](#sensor-blocks) | [Analog](#analog-blocks) | [Audio](#audio-blocks) | [Communication](#communication-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks) | [Lighting](#lighting-blocks) | [Logic](#logic-blocks) | [Memory](#memory-blocks) | [Programming](#programming-blocks) | [Protection](#protection-blocks) | [Security](#security-blocks) | [Test](#test-blocks)

### Display blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Backlight control](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [backlight](../../navigation/functional_block/display/backlight/README.md) / [adafruit](../../navigation/functional_block/display/backlight/adafruit/README.md) / [adaf_9c8c5a](../../navigation/functional_block/display/backlight/adafruit/adaf_9c8c5a/README.md) | Q1 MMBT2222 (unmatched) · [R5 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B7 · LCD panel 240 x 320](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [adafruit](../../navigation/functional_block/display/panel/adafruit/README.md) / [adaf_9c8c5a](../../navigation/functional_block/display/panel/adafruit/adaf_9c8c5a/README.md) | U$55 DISP_LCD_240X320_50PIN-2.4IN (unmatched) · [C8 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Resistor array](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [adafruit](../../navigation/functional_block/configuration/resistor_network/adafruit/README.md) / [adaf_9c8c5a](../../navigation/functional_block/configuration/resistor_network/adafruit/adaf_9c8c5a/README.md) | R13 100 (unmatched) |
| [B3 · Resistor array](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [adafruit](../../navigation/functional_block/configuration/resistor_network/adafruit/README.md) / [adaf_9c8c5a_b3](../../navigation/functional_block/configuration/resistor_network/adafruit/adaf_9c8c5a_b3/README.md) | R4 10K (unmatched) |
| [B29 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_9c8c5a](../../navigation/functional_block/configuration/strap/adafruit/adaf_9c8c5a/README.md) | SJ4 SOLDERJUMPERCLOSED (unmatched) |
| [B30 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_9c8c5a_b30](../../navigation/functional_block/configuration/strap/adafruit/adaf_9c8c5a_b30/README.md) | SJ1 SOLDERJUMPER_2WAY (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_9c8c5a](../../navigation/functional_block/indicator/activity/adafruit/adaf_9c8c5a/README.md) | [L0 RED](https://oom.lt/electronic_led_0805_red) · [R10 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Bus translation](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [dual_i2c](../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) / [adafruit](../../navigation/functional_block/level_translation/mosfet/dual_i2c/adafruit/README.md) / [adaf_9c8c5a](../../navigation/functional_block/level_translation/mosfet/dual_i2c/adafruit/adaf_9c8c5a/README.md) | [Q4 BSS138](https://oom.lt/electronic_transistor_sot_363_6_mosfet_n_channel_dual) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · ATSAMD51J20](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atsamd51j20](../../navigation/functional_block/controller/microcontroller/atsamd51j20/README.md) / [adafruit](../../navigation/functional_block/controller/microcontroller/atsamd51j20/adafruit/README.md) / [adaf_9c8c5a](../../navigation/functional_block/controller/microcontroller/atsamd51j20/adafruit/adaf_9c8c5a/README.md) | U$2 ATSAMD51J20 (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · AP2112-3.3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112](../../navigation/functional_block/power_supply/linear_regulator/ap2112/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/ap2112/adafruit/README.md) / [adaf_9c8c5a](../../navigation/functional_block/power_supply/linear_regulator/ap2112/adafruit/adaf_9c8c5a/README.md) | [U1 AP2112-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) · [C11 .1u](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C13 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C20 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B42 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B42)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_9c8c5a](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_9c8c5a/README.md) | [C12 .1u](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B43 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B43)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_9c8c5a_b43](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_9c8c5a_b43/README.md) | [C14 .1u](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B44 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B44)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_9c8c5a_b44](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_9c8c5a_b44/README.md) | [C15 .1u](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B45 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B45)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_9c8c5a_b45](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_9c8c5a_b45/README.md) | [C16 .1u](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B46 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B46)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_9c8c5a_b46](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_9c8c5a_b46/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B47 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B47)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_9c8c5a_b47](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_9c8c5a_b47/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B48 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B48)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_9c8c5a_b48](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_9c8c5a_b48/README.md) | [C18 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B49 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B49)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_9c8c5a_b49](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_9c8c5a_b49/README.md) | [C21 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B50 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B50)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_9c8c5a_b50](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_9c8c5a_b50/README.md) | [C22 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B51 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B51)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_9c8c5a_b51](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_9c8c5a_b51/README.md) | [C23 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B52 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B52)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_9c8c5a_b52](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_9c8c5a_b52/README.md) | [C24 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B53 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B53)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_9c8c5a_b53](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_9c8c5a_b53/README.md) | [C5 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B54 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B54)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_9c8c5a_b54](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_9c8c5a_b54/README.md) | [C7 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · ALS-PT21](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [light](../../navigation/functional_block/sensor/light/README.md) / [adafruit](../../navigation/functional_block/sensor/light/adafruit/README.md) / [adaf_9c8c5a](../../navigation/functional_block/sensor/light/adafruit/adaf_9c8c5a/README.md) | U4 ALS-PT21 (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_9c8c5a](../../navigation/functional_block/analog/capacitor/adafruit/adaf_9c8c5a/README.md) | [C10 .1u](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B11 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_9c8c5a_b11](../../navigation/functional_block/analog/capacitor/adafruit/adaf_9c8c5a_b11/README.md) | [C17 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B12 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_9c8c5a_b12](../../navigation/functional_block/analog/capacitor/adafruit/adaf_9c8c5a_b12/README.md) | [C19 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B13 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_9c8c5a_b13](../../navigation/functional_block/analog/capacitor/adafruit/adaf_9c8c5a_b13/README.md) | [C6 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B14 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_9c8c5a_b14](../../navigation/functional_block/analog/capacitor/adafruit/adaf_9c8c5a_b14/README.md) | [C9 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B15 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [adafruit](../../navigation/functional_block/analog/diode/adafruit/README.md) / [adaf_9c8c5a](../../navigation/functional_block/analog/diode/adafruit/adaf_9c8c5a/README.md) | [D1 3.6V](https://oom.lt/electronic_diode_schottky_sod_323) (candidate) |
| [B16 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [adafruit](../../navigation/functional_block/analog/diode/adafruit/README.md) / [adaf_9c8c5a_b16](../../navigation/functional_block/analog/diode/adafruit/adaf_9c8c5a_b16/README.md) | [D2 3.6V](https://oom.lt/electronic_diode_schottky_sod_323) (candidate) |
| [B17 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_9c8c5a](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_9c8c5a/README.md) | [R18 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B18 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_9c8c5a_b18](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_9c8c5a_b18/README.md) | [R19 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B19 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_9c8c5a_b19](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_9c8c5a_b19/README.md) | [R20 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B20 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_9c8c5a_b20](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_9c8c5a_b20/README.md) | [R8 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B21 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_9c8c5a_b21](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_9c8c5a_b21/README.md) | [R9 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B22 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_9c8c5a_b22](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_9c8c5a_b22/README.md) | [R22 47K](https://oom.lt/electronic_resistor_0603_47000_ohm) |
| [B23 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_9c8c5a](../../navigation/functional_block/analog/resistor/adafruit/adaf_9c8c5a/README.md) | [R11 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B24 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_9c8c5a_b24](../../navigation/functional_block/analog/resistor/adafruit/adaf_9c8c5a_b24/README.md) | [R12 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B25 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_9c8c5a_b25](../../navigation/functional_block/analog/resistor/adafruit/adaf_9c8c5a_b25/README.md) | [R21 47K](https://oom.lt/electronic_resistor_0603_47000_ohm) |

### Audio blocks

| Circuit and taxonomy | Components |
|---|---|
| [B26 · Amplifier](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [amplifier](../../navigation/functional_block/audio/amplifier/README.md) / [adafruit](../../navigation/functional_block/audio/amplifier/adafruit/README.md) / [adaf_9c8c5a](../../navigation/functional_block/audio/amplifier/adafruit/adaf_9c8c5a/README.md) | IC2 PAM8301 (unmatched) |
| [B27 · Speaker](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [speaker](../../navigation/functional_block/audio/speaker/README.md) / [adafruit](../../navigation/functional_block/audio/speaker/adafruit/README.md) / [adaf_9c8c5a](../../navigation/functional_block/audio/speaker/adafruit/adaf_9c8c5a/README.md) | SP1 7.5mm SPK (unmatched) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B28 · Radio](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [adafruit](../../navigation/functional_block/communication/radio/adafruit/README.md) / [adaf_9c8c5a](../../navigation/functional_block/communication/radio/adafruit/adaf_9c8c5a/README.md) | U3 NINA-W102 (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B31 · Swd](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [swd](../../navigation/functional_block/connector/header/swd/README.md) / [adafruit](../../navigation/functional_block/connector/header/swd/adafruit/README.md) / [adaf_9c8c5a](../../navigation/functional_block/connector/header/swd/adafruit/adaf_9c8c5a/README.md) | X3 2x5 0.05" SWD (unmatched) |
| [B32 · I2c](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [adafruit](../../navigation/functional_block/connector/i2c/adafruit/README.md) / [adaf_9c8c5a](../../navigation/functional_block/connector/i2c/adafruit/adaf_9c8c5a/README.md) | I2C0 JST PH 4 (unmatched) |
| [B33 · Jst](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [adafruit](../../navigation/functional_block/connector/jst/adafruit/README.md) / [adaf_9c8c5a](../../navigation/functional_block/connector/jst/adafruit/adaf_9c8c5a/README.md) | NEOPIX0 JST PH 3 (unmatched) |
| [B34 · Jst](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [adafruit](../../navigation/functional_block/connector/jst/adafruit/README.md) / [adaf_9c8c5a_b34](../../navigation/functional_block/connector/jst/adafruit/adaf_9c8c5a_b34/README.md) | SENSE0 JST PH 3 (unmatched) |
| [B35 · Speaker](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [speaker](../../navigation/functional_block/connector/speaker/README.md) / [adafruit](../../navigation/functional_block/connector/speaker/adafruit/README.md) / [adaf_9c8c5a](../../navigation/functional_block/connector/speaker/adafruit/adaf_9c8c5a/README.md) | CON1 CON_MOLEX_2P (unmatched) |
| [B36 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [adafruit](../../navigation/functional_block/connector/usb/adafruit/README.md) / [adaf_9c8c5a](../../navigation/functional_block/connector/usb/adafruit/adaf_9c8c5a/README.md) | X4 microUSB (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B37 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_9c8c5a](../../navigation/functional_block/input/switch/adafruit/adaf_9c8c5a/README.md) | RESET0 EVQQ 6mm (unmatched) |

### Lighting blocks

| Circuit and taxonomy | Components |
|---|---|
| [B38 · Ws2812](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [addressable_led](../../navigation/functional_block/lighting/addressable_led/README.md) / [ws2812](../../navigation/functional_block/lighting/addressable_led/ws2812/README.md) / [adafruit](../../navigation/functional_block/lighting/addressable_led/ws2812/adafruit/README.md) / [adaf_9c8c5a](../../navigation/functional_block/lighting/addressable_led/ws2812/adafruit/adaf_9c8c5a/README.md) | LED1 WS2812B3535 (unmatched) |

### Logic blocks

| Circuit and taxonomy | Components |
|---|---|
| [B39 · Buffer](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [buffer](../../navigation/functional_block/logic/buffer/README.md) / [adafruit](../../navigation/functional_block/logic/buffer/adafruit/README.md) / [adaf_9c8c5a](../../navigation/functional_block/logic/buffer/adafruit/adaf_9c8c5a/README.md) | IC1 74AHC1G125 (unmatched) |

### Memory blocks

| Circuit and taxonomy | Components |
|---|---|
| [B40 · Flash](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [flash](../../navigation/functional_block/memory/flash/README.md) / [adafruit](../../navigation/functional_block/memory/flash/adafruit/README.md) / [adaf_9c8c5a](../../navigation/functional_block/memory/flash/adafruit/adaf_9c8c5a/README.md) | U2 GD25Q64 (unmatched) |
| [B41 · Removable](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B41)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [adafruit](../../navigation/functional_block/memory/removable/adafruit/README.md) / [adaf_9c8c5a](../../navigation/functional_block/memory/removable/adafruit/adaf_9c8c5a/README.md) | X1 microSD (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B55 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B55)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [adafruit](../../navigation/functional_block/programming/reset_bias/adafruit/README.md) / [adaf_9c8c5a](../../navigation/functional_block/programming/reset_bias/adafruit/adaf_9c8c5a/README.md) | [R15 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B56 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B56)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [adafruit](../../navigation/functional_block/programming/reset_bias/adafruit/README.md) / [adaf_9c8c5a_b56](../../navigation/functional_block/programming/reset_bias/adafruit/adaf_9c8c5a_b56/README.md) | [R6 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Protection blocks

| Circuit and taxonomy | Components |
|---|---|
| [B57 · Fuse](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B57)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [fuse](../../navigation/functional_block/protection/fuse/README.md) / [adafruit](../../navigation/functional_block/protection/fuse/adafruit/README.md) / [adaf_9c8c5a](../../navigation/functional_block/protection/fuse/adafruit/adaf_9c8c5a/README.md) | PTC1 500mA (unmatched) |

### Security blocks

| Circuit and taxonomy | Components |
|---|---|
| [B58 · Authentication](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B58)<br>[functional_block](../../navigation/functional_block/README.md) / [security](../../navigation/functional_block/security/README.md) / [authentication](../../navigation/functional_block/security/authentication/README.md) / [adafruit](../../navigation/functional_block/security/authentication/adafruit/README.md) / [adaf_9c8c5a](../../navigation/functional_block/security/authentication/adafruit/adaf_9c8c5a/README.md) | IC3 ATECCX08 (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B59 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B59)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_9c8c5a](../../navigation/functional_block/test/contact/adafruit/adaf_9c8c5a/README.md) | TP7 TESTPOINTROUND1.5MM (unmatched) |
| [B60 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B60)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_9c8c5a_b60](../../navigation/functional_block/test/contact/adafruit/adaf_9c8c5a_b60/README.md) | TP8 TESTPOINTROUND1.5MM (unmatched) |
| [B61 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a&block=B61)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_9c8c5a_b61](../../navigation/functional_block/test/contact/adafruit/adaf_9c8c5a_b61/README.md) | TP9 TESTPOINTROUND1.5MM (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U$55 is the 2.4 inch display. U3 NINA uses IC1 for MISO. IC3 shares the translated I2C path.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

61 blocks · 364 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm U4 ALS-PT21 versus PT26-21C footprint.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [X3](oomp_normalized/presentation/functional_blocks.html#B31) | SWD debug | SWDIO and SWCLK reach the controller. Check reset and target supply before attaching a probe. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED1](oomp_normalized/presentation/functional_blocks.html#B38)

Input side · U$2.49

Output side · no further contact on this net
<!-- catalogue-blocks:end -->
