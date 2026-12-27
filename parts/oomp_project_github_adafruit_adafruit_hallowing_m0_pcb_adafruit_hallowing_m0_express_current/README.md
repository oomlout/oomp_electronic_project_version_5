# Adafruit Hallowing M0 Express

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

OOMP matched **32 of 55 eligible references (58.2%)**. Those matches cover 14 distinct catalogue entries. The matcher excluded 95 other references. The PCB contains 71 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C4, C7, C9, C13, C14 | 7 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C5, C6, C8, C10, C11, C15 | 7 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| CHG0 | 1 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| IC4 | 1 | [`electronic_sensor_accelerometer_lga_16_st_lis3dhtr`](https://oom.lt/electronic_sensor_accelerometer_lga_16_st_lis3dhtr) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| L0 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q3 | 1 | [`electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138`](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_array_4_x_0603_convex_100000_ohm_8_pin`](https://oom.lt/electronic_resistor_array_4_x_0603_convex_100000_ohm_8_pin) | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | awaiting render |
| R2, R5, R6 | 3 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R8 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R9 | 2 | [`electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin`](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | awaiting render |
| R7 | 1 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R12, R13 | 2 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U2 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$31, U$32 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| D2 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| D4 | MBR120 | SOD-123 | Component family was inferred, but package size was not. |
| I2C0 | JST PH 4 | JSTPH4 | No supported OOMP component family could be inferred. |
| LED1 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| MS1 | FEATHERWING_SMTDUALNOHOLES | FEATHERWING_SMT_NOHOLES | No supported OOMP component family could be inferred. |
| NEOPIXEL0 | JST PH 3 | JSTPH3 | No supported OOMP component family could be inferred. |
| PIR0 | JST PH 3 | JSTPH3 | No supported OOMP component family could be inferred. |
| Q1 | DMG341 | SOT23-R | Component family was inferred, but package size was not. |
| Q2 | DMG341 | SOT23-R | Component family was inferred, but package size was not. |
| SW1 | SPST_TACT-KMR2 | KMR2 | No supported OOMP component family could be inferred. |
| SW2 | Slide Switch | EG1390 | No supported OOMP component family could be inferred. |
| TFT0 | DISP_LCD_ST7735_1.44IN | TFT_1.44IN_128_128 | No supported OOMP component family could be inferred. |
| U1 | 2MB Flash | SOIC8_208MIL | No supported OOMP component family could be inferred. |
| U3 | MCP73831T-2ACI/OT | SOT23-5 | No supported OOMP component family could be inferred. |
| U4 | ALS-PT21 | ALS-PT26-21C | Component family was inferred, but package size was not. |
| U5 | PAM8302AASCR | MSOP8_0.65MM | No supported OOMP component family could be inferred. |
| U$4 | ATSAMD21G18_QFN | TQFN48_7MM | No supported OOMP component family could be inferred. |
| U$13 | CON_MOLEX_2P | 53398-0271 | No supported OOMP component family could be inferred. |
| VR2 | 10K trim | TRIMPOT_BOURNS_3303W | No supported OOMP component family could be inferred. |
| X1 | JSTPH | JSTPH2 | No supported OOMP component family could be inferred. |
| X3 | microUSB | 4UCONN_20329_V2 | No supported OOMP component family could be inferred. |
| X6 | CON_JST_PH_2PIN_MTPH2 | JSTPH2 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Hallowing-M0-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8396) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_hallowing_m0_pcb_adafruit_hallowing_m0_express_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [controller](../../navigation/board_pattern/controller/README.md) / [wearable](../../navigation/board_pattern/controller/wearable/README.md) / [adafruit](../../navigation/board_pattern/controller/wearable/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Hallowing M0 Express modules">](oomp_normalized/presentation/module_square.svg)

[Connector](#connector-blocks) | [Configuration](#configuration-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Display](#display-blocks) | [Power supply](#power-supply-blocks) | [Sensor](#sensor-blocks) | [Analog](#analog-blocks) | [Audio](#audio-blocks) | [Battery](#battery-blocks) | [Input](#input-blocks) | [Lighting](#lighting-blocks) | [Memory](#memory-blocks) | [Test](#test-blocks)

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Sew tabs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8396&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [sew_tab](../../navigation/functional_block/connector/sew_tab/README.md) / [adafruit](../../navigation/functional_block/connector/sew_tab/adafruit/README.md) / [adaf_4d8396](../../navigation/functional_block/connector/sew_tab/adafruit/adaf_4d8396/README.md) | TP4 SEWTAPPCB_ALLIGATOR (unmatched) · TP29 SEWTAP_ALLILONG (unmatched) · TP3 SEWTAP_ALLILONG (unmatched) |
| [B34 · Audio](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8396&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [audio](../../navigation/functional_block/connector/audio/README.md) / [adafruit](../../navigation/functional_block/connector/audio/adafruit/README.md) / [adaf_4d8396](../../navigation/functional_block/connector/audio/adafruit/adaf_4d8396/README.md) | U$13 CON_MOLEX_2P (unmatched) |
| [B35 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8396&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [adafruit](../../navigation/functional_block/connector/contact/adafruit/README.md) / [adaf_4d8396](../../navigation/functional_block/connector/contact/adafruit/adaf_4d8396/README.md) | X6 CON_JST_PH_2PIN_MTPH2 (unmatched) |
| [B36 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8396&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [adafruit](../../navigation/functional_block/connector/contact/adafruit/README.md) / [adaf_4d8396_b36](../../navigation/functional_block/connector/contact/adafruit/adaf_4d8396_b36/README.md) | X1 JSTPH (unmatched) |
| [B37 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8396&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [adafruit](../../navigation/functional_block/connector/contact/adafruit/README.md) / [adaf_4d8396_b37](../../navigation/functional_block/connector/contact/adafruit/adaf_4d8396_b37/README.md) | TP28 SEWTAPPCB_ALLIGATOR (unmatched) |
| [B38 · Feather](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8396&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [feather](../../navigation/functional_block/connector/header/feather/README.md) / [adafruit](../../navigation/functional_block/connector/header/feather/adafruit/README.md) / [adaf_4d8396](../../navigation/functional_block/connector/header/feather/adafruit/adaf_4d8396/README.md) | MS1 FEATHERWING_SMTDUALNOHOLES (unmatched) |
| [B39 · I2c](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8396&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [adafruit](../../navigation/functional_block/connector/i2c/adafruit/README.md) / [adaf_4d8396](../../navigation/functional_block/connector/i2c/adafruit/adaf_4d8396/README.md) | I2C0 JST PH 4 (unmatched) |
| [B40 · Jst](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8396&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [adafruit](../../navigation/functional_block/connector/jst/adafruit/README.md) / [adaf_4d8396](../../navigation/functional_block/connector/jst/adafruit/adaf_4d8396/README.md) | NEOPIXEL0 JST PH 3 (unmatched) |
| [B41 · Jst](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8396&block=B41)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [adafruit](../../navigation/functional_block/connector/jst/adafruit/README.md) / [adaf_4d8396_b41](../../navigation/functional_block/connector/jst/adafruit/adaf_4d8396_b41/README.md) | PIR0 JST PH 3 (unmatched) |
| [B42 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8396&block=B42)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [adafruit](../../navigation/functional_block/connector/usb/adafruit/README.md) / [adaf_4d8396](../../navigation/functional_block/connector/usb/adafruit/adaf_4d8396/README.md) | X3 microUSB (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Resistor array](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8396&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [adafruit](../../navigation/functional_block/configuration/resistor_network/adafruit/README.md) / [adaf_4d8396](../../navigation/functional_block/configuration/resistor_network/adafruit/adaf_4d8396/README.md) | [R1 100K](https://oom.lt/electronic_resistor_array_4_x_0603_convex_100000_ohm_8_pin) |
| [B3 · Resistor array](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8396&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [adafruit](../../navigation/functional_block/configuration/resistor_network/adafruit/README.md) / [adaf_4d8396_b3](../../navigation/functional_block/configuration/resistor_network/adafruit/adaf_4d8396_b3/README.md) | [R9 10K](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) |
| [B4 · Resistor array](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8396&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [adafruit](../../navigation/functional_block/configuration/resistor_network/adafruit/README.md) / [adaf_4d8396_b4](../../navigation/functional_block/configuration/resistor_network/adafruit/adaf_4d8396_b4/README.md) | [R4 10K](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) |
| [B33 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8396&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_4d8396](../../navigation/functional_block/configuration/strap/adafruit/adaf_4d8396/README.md) | SJ1 SOLDERJUMPER_2WAY (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8396&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_4d8396](../../navigation/functional_block/indicator/activity/adafruit/adaf_4d8396/README.md) | [CHG0 ORANGE](https://oom.lt/electronic_led_0805) · [R2 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B6 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8396&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_4d8396_b6](../../navigation/functional_block/indicator/activity/adafruit/adaf_4d8396_b6/README.md) | [L0 RED](https://oom.lt/electronic_led_0805_red) · [R7 2.2K](https://oom.lt/electronic_resistor_0603_2200_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · ATSAMD21G18_QFN](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8396&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atsamd21g18qfn](../../navigation/functional_block/controller/microcontroller/atsamd21g18qfn/README.md) / [adafruit](../../navigation/functional_block/controller/microcontroller/atsamd21g18qfn/adafruit/README.md) / [adaf_4d8396](../../navigation/functional_block/controller/microcontroller/atsamd21g18qfn/adafruit/adaf_4d8396/README.md) | U$4 ATSAMD21G18_QFN (unmatched) · [C4 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

### Display blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · LCD panel](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8396&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [st7735144](../../navigation/functional_block/display/panel/st7735144/README.md) / [adafruit](../../navigation/functional_block/display/panel/st7735144/adafruit/README.md) / [adaf_4d8396](../../navigation/functional_block/display/panel/st7735144/adafruit/adaf_4d8396/README.md) | TFT0 DISP_LCD_ST7735_1.44IN (unmatched) · [C8 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C7 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · AP2112-3.3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8396&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112](../../navigation/functional_block/power_supply/linear_regulator/ap2112/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/ap2112/adafruit/README.md) / [adaf_4d8396](../../navigation/functional_block/power_supply/linear_regulator/ap2112/adafruit/adaf_4d8396/README.md) | [U2 AP2112-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) |
| [B47 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8396&block=B47)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_4d8396](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_4d8396/README.md) | [C10 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B48 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8396&block=B48)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_4d8396_b48](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_4d8396_b48/README.md) | [C11 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B49 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8396&block=B49)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_4d8396_b49](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_4d8396_b49/README.md) | [C5 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B50 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8396&block=B50)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_4d8396_b50](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_4d8396_b50/README.md) | [C3 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · LIS3DH](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8396&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [motion](../../navigation/functional_block/sensor/motion/README.md) / [lis3dh](../../navigation/functional_block/sensor/motion/lis3dh/README.md) / [adafruit](../../navigation/functional_block/sensor/motion/lis3dh/adafruit/README.md) / [adaf_4d8396](../../navigation/functional_block/sensor/motion/lis3dh/adafruit/adaf_4d8396/README.md) | [IC4 LIS3DH](https://oom.lt/electronic_sensor_accelerometer_lga_16_st_lis3dhtr) · [C2 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B11 · ALS-PT21](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8396&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [optical](../../navigation/functional_block/sensor/optical/README.md) / [phototransistor](../../navigation/functional_block/sensor/optical/phototransistor/README.md) / [adafruit](../../navigation/functional_block/sensor/optical/phototransistor/adafruit/README.md) / [adaf_4d8396](../../navigation/functional_block/sensor/optical/phototransistor/adafruit/adaf_4d8396/README.md) | U4 ALS-PT21 (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8396&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_4d8396](../../navigation/functional_block/analog/capacitor/adafruit/adaf_4d8396/README.md) | [C15 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B13 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8396&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_4d8396_b13](../../navigation/functional_block/analog/capacitor/adafruit/adaf_4d8396_b13/README.md) | [C6 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B14 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8396&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_4d8396_b14](../../navigation/functional_block/analog/capacitor/adafruit/adaf_4d8396_b14/README.md) | [C1 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B15 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8396&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_4d8396_b15](../../navigation/functional_block/analog/capacitor/adafruit/adaf_4d8396_b15/README.md) | [C13 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B16 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8396&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_4d8396_b16](../../navigation/functional_block/analog/capacitor/adafruit/adaf_4d8396_b16/README.md) | [C14 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B17 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8396&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_4d8396_b17](../../navigation/functional_block/analog/capacitor/adafruit/adaf_4d8396_b17/README.md) | [C9 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B18 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8396&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [adafruit](../../navigation/functional_block/analog/diode/adafruit/README.md) / [adaf_4d8396](../../navigation/functional_block/analog/diode/adafruit/adaf_4d8396/README.md) | [D1 3.6V](https://oom.lt/electronic_diode_zener_sod_323) (candidate) |
| [B19 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8396&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [adafruit](../../navigation/functional_block/analog/diode/adafruit/README.md) / [adaf_4d8396_b19](../../navigation/functional_block/analog/diode/adafruit/adaf_4d8396_b19/README.md) | [D2 3.6V](https://oom.lt/electronic_diode_zener_sod_323) (candidate) |
| [B20 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8396&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [adafruit](../../navigation/functional_block/analog/diode/adafruit/README.md) / [adaf_4d8396_b20](../../navigation/functional_block/analog/diode/adafruit/adaf_4d8396_b20/README.md) | [D4 MBR120](https://oom.lt/electronic_diode_schottky_sod_123) (candidate) |
| [B21 · Potentiometer](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8396&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [potentiometer](../../navigation/functional_block/analog/potentiometer/README.md) / [adafruit](../../navigation/functional_block/analog/potentiometer/adafruit/README.md) / [adaf_4d8396](../../navigation/functional_block/analog/potentiometer/adafruit/adaf_4d8396/README.md) | VR2 10K trim (unmatched) |
| [B22 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8396&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_4d8396](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_4d8396/README.md) | [R3 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B23 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8396&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_4d8396_b23](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_4d8396_b23/README.md) | [R8 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B24 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8396&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_4d8396](../../navigation/functional_block/analog/resistor/adafruit/adaf_4d8396/README.md) | [R12 100](https://oom.lt/electronic_resistor_0603_100_ohm) |
| [B25 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8396&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_4d8396_b25](../../navigation/functional_block/analog/resistor/adafruit/adaf_4d8396_b25/README.md) | [R13 100](https://oom.lt/electronic_resistor_0603_100_ohm) |
| [B26 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8396&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_4d8396_b26](../../navigation/functional_block/analog/resistor/adafruit/adaf_4d8396_b26/README.md) | [R5 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B27 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8396&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_4d8396_b27](../../navigation/functional_block/analog/resistor/adafruit/adaf_4d8396_b27/README.md) | [R6 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B28 · Transistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8396&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [adafruit](../../navigation/functional_block/analog/transistor/adafruit/README.md) / [adaf_4d8396](../../navigation/functional_block/analog/transistor/adafruit/adaf_4d8396/README.md) | [Q3 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) |
| [B29 · Transistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8396&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [adafruit](../../navigation/functional_block/analog/transistor/adafruit/README.md) / [adaf_4d8396_b29](../../navigation/functional_block/analog/transistor/adafruit/adaf_4d8396_b29/README.md) | Q1 DMG341 (unmatched) |
| [B30 · Transistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8396&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [adafruit](../../navigation/functional_block/analog/transistor/adafruit/README.md) / [adaf_4d8396_b30](../../navigation/functional_block/analog/transistor/adafruit/adaf_4d8396_b30/README.md) | Q2 DMG341 (unmatched) |

### Audio blocks

| Circuit and taxonomy | Components |
|---|---|
| [B31 · Amplifier](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8396&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [amplifier](../../navigation/functional_block/audio/amplifier/README.md) / [adafruit](../../navigation/functional_block/audio/amplifier/adafruit/README.md) / [adaf_4d8396](../../navigation/functional_block/audio/amplifier/adafruit/adaf_4d8396/README.md) | U5 PAM8302AASCR (unmatched) |

### Battery blocks

| Circuit and taxonomy | Components |
|---|---|
| [B32 · Charger](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8396&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [adafruit](../../navigation/functional_block/battery/charger/adafruit/README.md) / [adaf_4d8396](../../navigation/functional_block/battery/charger/adafruit/adaf_4d8396/README.md) | U3 MCP73831T-2ACI/OT (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B43 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8396&block=B43)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_4d8396](../../navigation/functional_block/input/switch/adafruit/adaf_4d8396/README.md) | SW1 SPST_TACT-KMR2 (unmatched) |
| [B44 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8396&block=B44)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_4d8396_b44](../../navigation/functional_block/input/switch/adafruit/adaf_4d8396_b44/README.md) | SW2 Slide Switch (unmatched) |

### Lighting blocks

| Circuit and taxonomy | Components |
|---|---|
| [B45 · Ws2812](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8396&block=B45)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [addressable_led](../../navigation/functional_block/lighting/addressable_led/README.md) / [ws2812](../../navigation/functional_block/lighting/addressable_led/ws2812/README.md) / [adafruit](../../navigation/functional_block/lighting/addressable_led/ws2812/adafruit/README.md) / [adaf_4d8396](../../navigation/functional_block/lighting/addressable_led/ws2812/adafruit/adaf_4d8396/README.md) | LED1 WS2812B3535 (unmatched) |

### Memory blocks

| Circuit and taxonomy | Components |
|---|---|
| [B46 · Flash](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8396&block=B46)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [flash](../../navigation/functional_block/memory/flash/README.md) / [adafruit](../../navigation/functional_block/memory/flash/adafruit/README.md) / [adaf_4d8396](../../navigation/functional_block/memory/flash/adafruit/adaf_4d8396/README.md) | U1 2MB Flash (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B51 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8396&block=B51)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_4d8396](../../navigation/functional_block/test/contact/adafruit/adaf_4d8396/README.md) | TP1 TESTPOINTROUND1.5MM (unmatched) |
| [B52 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8396&block=B52)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_4d8396_b52](../../navigation/functional_block/test/contact/adafruit/adaf_4d8396_b52/README.md) | TP2 TESTPOINTROUND1.5MM (unmatched) |
| [B53 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8396&block=B53)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_4d8396_b53](../../navigation/functional_block/test/contact/adafruit/adaf_4d8396_b53/README.md) | TP5 TESTPOINTROUND1.5MM (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U4 value ALS-PT21 differs from PT26-21C footprint. U1 is marked 2MB flash. U5 feeds the speaker. Check display and power routing.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

53 blocks · 310 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm light sensor U4. ALS-PT21 value and PT26-21C package disagree.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [MS1](oomp_normalized/presentation/functional_blocks.html#B38) | Feather host | SDA and SCL reach the accelerometer. MISO, MOSI, SCK, TX and RX reach the SAMD. Check shared pins. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED1](oomp_normalized/presentation/functional_blocks.html#B45)

Input side · U$4.21

Output side · no further contact on this net
<!-- catalogue-blocks:end -->
