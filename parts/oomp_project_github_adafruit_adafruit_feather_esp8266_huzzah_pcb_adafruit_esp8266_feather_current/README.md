# Adafruit ESP8266 Feather

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_feather_esp8266_huzzah_pcb_adafruit_esp8266_feather_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_feather_esp8266_huzzah_pcb_adafruit_esp8266_feather_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **22 of 32 eligible references (68.8%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 42 other references. The PCB contains 42 footprints. The last render placed 18 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2, C3, C6, C8 | 4 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C7 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| CHG0 | 1 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| D3 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_16_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R3, R4, R5, R7, R8, R9 | 7 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R10, R11 | 3 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R6 | 1 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$31, U$32 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D4 | MBR120 | SOD-123 | Component family was inferred, but package size was not. |
| IC1 | CP2104 | QFN24_4MM_SMSC | No supported OOMP component family could be inferred. |
| Q1 | mmbt2222 | SOT23-3 | Component family was inferred, but package size was not. |
| Q2 | mmbt2222 | SOT23-3 | Component family was inferred, but package size was not. |
| SW2 | KMR2 | BTN_KMR2_4.6X2.8 | No supported OOMP component family could be inferred. |
| U2 | SPX3819 | SOT23-5 | No supported OOMP component family could be inferred. |
| U3 | MCP73831T-2ACI/OT | SOT23-5 | No supported OOMP component family could be inferred. |
| X1 | JSTPH | JSTPH2 | No supported OOMP component family could be inferred. |
| X2 | ESP-12 | ESP-12E | No supported OOMP component family could be inferred. |
| X4 | 20329 | 4UCONN_20329_V2 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **402 DRC violations** (70 errors and 332 warnings) and **30 unconnected items**. 12 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-Feather-ESP8266-HUZZAH-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3a917) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_feather_esp8266_huzzah_pcb_adafruit_esp8266_feather_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [esp8266](../../navigation/board_pattern/mcu_breakout/esp8266/README.md) / [adafruit](../../navigation/board_pattern/mcu_breakout/esp8266/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit ESP8266 Feather modules">](oomp_normalized/presentation/module_square.svg)

[Programming](#programming-blocks) | [Battery](#battery-blocks) | [Communication](#communication-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks)

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Boot](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3a917&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [boot](../../navigation/functional_block/programming/boot/README.md) / [adafruit](../../navigation/functional_block/programming/boot/adafruit/README.md) / [adaf_a3a917](../../navigation/functional_block/programming/boot/adafruit/adaf_a3a917/README.md) | Q1 mmbt2222 (unmatched) · [R4 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · Q2 mmbt2222 (unmatched) · [R5 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B20 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3a917&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [adafruit](../../navigation/functional_block/programming/reset/adafruit/README.md) / [adaf_a3a917](../../navigation/functional_block/programming/reset/adafruit/adaf_a3a917/README.md) | SW2 KMR2 (unmatched) |
| [B21 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3a917&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [adafruit](../../navigation/functional_block/programming/reset_bias/adafruit/README.md) / [adaf_a3a917](../../navigation/functional_block/programming/reset_bias/adafruit/adaf_a3a917/README.md) | [R3 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Battery blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Charger](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3a917&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [adafruit](../../navigation/functional_block/battery/charger/adafruit/README.md) / [adaf_a3a917](../../navigation/functional_block/battery/charger/adafruit/adaf_a3a917/README.md) | U3 MCP73831T-2ACI/OT (unmatched) · [R8 10K\](https://oom.lt/electronic_resistor_0603_10000_ohm) · SJ1 SOLDERJUMPER_CLOSED (unmatched) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Cp2104](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3a917&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [cp2104](../../navigation/functional_block/communication/usb_uart/cp2104/README.md) / [adafruit](../../navigation/functional_block/communication/usb_uart/cp2104/adafruit/README.md) / [adaf_a3a917](../../navigation/functional_block/communication/usb_uart/cp2104/adafruit/adaf_a3a917/README.md) | IC1 CP2104 (unmatched) · [R11 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3a917&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_a3a917](../../navigation/functional_block/indicator/activity/adafruit/adaf_a3a917/README.md) | [CHG0 ORANGE](https://oom.lt/electronic_led_0805) · [R2 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B5 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3a917&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_a3a917_b5](../../navigation/functional_block/indicator/activity/adafruit/adaf_a3a917_b5/README.md) | [D3 RED](https://oom.lt/electronic_led_0805_red) · [R10 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · ESP-12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3a917&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [esp8266](../../navigation/functional_block/controller/microcontroller/esp8266/README.md) / [adafruit](../../navigation/functional_block/controller/microcontroller/esp8266/adafruit/README.md) / [adaf_a3a917](../../navigation/functional_block/controller/microcontroller/esp8266/adafruit/adaf_a3a917/README.md) | X2 ESP-12 (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · SPX3819](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3a917&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [spx3819](../../navigation/functional_block/power_supply/linear_regulator/spx3819/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/spx3819/adafruit/README.md) / [adaf_a3a917](../../navigation/functional_block/power_supply/linear_regulator/spx3819/adafruit/adaf_a3a917/README.md) | U2 SPX3819 (unmatched) · [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C8 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B16 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3a917&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_a3a917](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_a3a917/README.md) | [C3 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B17 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3a917&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_a3a917_b17](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_a3a917_b17/README.md) | [C6 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B18 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3a917&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_ea3f5a](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_ea3f5a/README.md) | [C7 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B19 · Enable](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3a917&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [enable](../../navigation/functional_block/power_supply/enable/README.md) / [adafruit](../../navigation/functional_block/power_supply/enable/adafruit/README.md) / [adaf_a3a917](../../navigation/functional_block/power_supply/enable/adafruit/adaf_a3a917/README.md) | [R7 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3a917&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [adafruit](../../navigation/functional_block/analog/diode/adafruit/README.md) / [adaf_a3a917](../../navigation/functional_block/analog/diode/adafruit/adaf_a3a917/README.md) | [D4 MBR120](https://oom.lt/electronic_diode_schottky_sod_123) (candidate) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Pulldown](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3a917&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pulldown](../../navigation/functional_block/configuration/pulldown/README.md) / [adafruit](../../navigation/functional_block/configuration/pulldown/adafruit/README.md) / [adaf_a3a917](../../navigation/functional_block/configuration/pulldown/adafruit/adaf_a3a917/README.md) | [R6 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) |
| [B10 · Pullup](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3a917&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pullup](../../navigation/functional_block/configuration/pullup/README.md) / [adafruit](../../navigation/functional_block/configuration/pullup/adafruit/README.md) / [adaf_a3a917](../../navigation/functional_block/configuration/pullup/adafruit/adaf_a3a917/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B11 · Pullup](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3a917&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pullup](../../navigation/functional_block/configuration/pullup/README.md) / [adafruit](../../navigation/functional_block/configuration/pullup/adafruit/README.md) / [adaf_a3a917_b11](../../navigation/functional_block/configuration/pullup/adafruit/adaf_a3a917_b11/README.md) | [R9 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Battery](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3a917&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [adafruit](../../navigation/functional_block/connector/battery/adafruit/README.md) / [adaf_47254b](../../navigation/functional_block/connector/battery/adafruit/adaf_47254b/README.md) | X1 JSTPH (unmatched) |
| [B13 · I²C access + SPI access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3a917&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_a3a917](../../navigation/functional_block/connector/header/adafruit/adaf_a3a917/README.md) | [JP3 HEADER-1X12](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |
| [B14 · SPI access + UART serial](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3a917&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_a3a917_b14](../../navigation/functional_block/connector/header/adafruit/adaf_a3a917_b14/README.md) | [JP1 HEADER-1X16ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) |
| [B15 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3a917&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [adafruit](../../navigation/functional_block/connector/usb/adafruit/README.md) / [adaf_a3a917](../../navigation/functional_block/connector/usb/adafruit/adaf_a3a917/README.md) | X4 20329 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1 carries UART, SPI and reset. JP3 repeats SPI and adds I2C and GPIO0. Q1 and Q2 link CP2104 DTR and RTS to reset and GPIO0. SJ1 separates the charger from VBAT.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

21 blocks · 148 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B13) | I²C access + SPI access | Exposes EN, GPIO0, GPIO2, GPIO4/SDA, GPIO5/SCL, GPIO12/MISO, GPIO13/MOSI and more · connects to X2 ESP-12 / R7 10K |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B14) | SPI access + UART serial | Exposes 3.3V, ADC, CH_PD, GND, GPIO12/MISO, GPIO13/MOSI, GPIO14/SCK and more · connects to X2 ESP-12 / SW2 KMR2 |
<!-- catalogue-blocks:end -->
