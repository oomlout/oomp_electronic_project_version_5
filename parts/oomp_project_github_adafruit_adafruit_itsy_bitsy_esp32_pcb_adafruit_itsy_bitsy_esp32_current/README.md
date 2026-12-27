# Adafruit ItsyBitsy ESP32

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_itsy_bitsy_esp32_pcb_adafruit_itsy_bitsy_esp32_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_itsy_bitsy_esp32_pcb_adafruit_itsy_bitsy_esp32_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **25 of 36 eligible references (69.4%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 95 other references. The PCB contains 87 footprints. The last render placed 23 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C5, C7, C8 | 4 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3, C4, C10, C14 | 4 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C15, C22 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1, D3 | 2 | [`electronic_diode_schottky_sod_323_infineon_bat20j`](https://oom.lt/electronic_diode_schottky_sod_323_infineon_bat20j) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| D2 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP2, JP4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_14_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_14_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2, R4, R6, R7, R8 | 6 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R9 | 2 | [`electronic_resistor_0603_47000_ohm`](https://oom.lt/electronic_resistor_0603_47000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5 | 1 | [`electronic_resistor_0603_20000_ohm`](https://oom.lt/electronic_resistor_0603_20000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U2 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CONN1 | STEMMA_I2C_QTRA | JST_SH4_RA | Component family was inferred, but package size was not. |
| E$1 | — | ADAFRUIT_2.5MM | No supported OOMP component family could be inferred. |
| E$2 | — | ADAFRUIT_3.5MM | No supported OOMP component family could be inferred. |
| IC1 | 74AHCT1G125DCKR | SC70-5 | No supported OOMP component family could be inferred. |
| IC4 | CH9102F | QFN24_4MM_SMSC | No supported OOMP component family could be inferred. |
| LED2 | WS2812B_SK6805_1515 | SK6805_1515 | Component family was inferred, but package size was not. |
| Q5 | DUAL NPN | SOT363 | Component family was inferred, but package size was not. |
| SW1 | KMR2 | BTN_RKB2_4.6X2.8 | No supported OOMP component family could be inferred. |
| SW2 | KMR2 | BTN_RKB2_4.6X2.8 | No supported OOMP component family could be inferred. |
| X3 | ESP32-PICO-MINI-02MINI | ESP32-PICO-MINI | No supported OOMP component family could be inferred. |
| X4 | 20329 | 4UCONN_20329_SLIM | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **298 DRC violations** (176 errors and 122 warnings) and **60 unconnected items**. 15 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-ItsyBitsy-ESP32-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35afdc) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_itsy_bitsy_esp32_pcb_adafruit_itsy_bitsy_esp32_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [esp32](../../navigation/board_pattern/mcu_breakout/esp32/README.md) / [adafruit](../../navigation/board_pattern/mcu_breakout/esp32/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Itsy Bitsy ESP32 modules">](oomp_normalized/presentation/module_square.svg)

[Power supply](#power-supply-blocks) | [Programming](#programming-blocks) | [Connector](#connector-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Analog](#analog-blocks) | [Communication](#communication-blocks) | [Input](#input-blocks)

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Diode or](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35afdc&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [diode_or](../../navigation/functional_block/power_supply/diode_or/README.md) / [adafruit](../../navigation/functional_block/power_supply/diode_or/adafruit/README.md) / [adaf_35afdc](../../navigation/functional_block/power_supply/diode_or/adafruit/adaf_35afdc/README.md) | [D1 BAT20J](https://oom.lt/electronic_diode_schottky_sod_323_infineon_bat20j) · [D3 BAT20J](https://oom.lt/electronic_diode_schottky_sod_323_infineon_bat20j) |
| [B2 · Voltage sense](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35afdc&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [voltage_sense](../../navigation/functional_block/power_supply/voltage_sense/README.md) / [adafruit](../../navigation/functional_block/power_supply/voltage_sense/adafruit/README.md) / [adaf_35afdc](../../navigation/functional_block/power_supply/voltage_sense/adafruit/adaf_35afdc/README.md) | [R5 20K](https://oom.lt/electronic_resistor_0603_20000_ohm) · [R3 47K](https://oom.lt/electronic_resistor_0603_47000_ohm) |
| [B7 · RT9080-3.3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35afdc&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [rt9080](../../navigation/functional_block/power_supply/linear_regulator/rt9080/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/rt9080/adafruit/README.md) / [adaf_35afdc](../../navigation/functional_block/power_supply/linear_regulator/rt9080/adafruit/adaf_35afdc/README.md) | [U2 RT9080-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C5 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C7 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C8 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C3 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B17 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35afdc&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_35afdc](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_35afdc/README.md) | [C15 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B18 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35afdc&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_35afdc_b18](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_35afdc_b18/README.md) | [C22 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B19 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35afdc&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_35afdc_b19](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_35afdc_b19/README.md) | [C10 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B20 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35afdc&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_35afdc_b20](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_35afdc_b20/README.md) | [C4 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B21 · Enable](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35afdc&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [enable](../../navigation/functional_block/power_supply/enable/README.md) / [adafruit](../../navigation/functional_block/power_supply/enable/adafruit/README.md) / [adaf_35afdc](../../navigation/functional_block/power_supply/enable/adafruit/adaf_35afdc/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Boot](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35afdc&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [boot](../../navigation/functional_block/programming/boot/README.md) / [adafruit](../../navigation/functional_block/programming/boot/adafruit/README.md) / [adaf_35afdc](../../navigation/functional_block/programming/boot/adafruit/adaf_35afdc/README.md) | Q5 DUAL NPN (unmatched) · [R6 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R7 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [C14 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [R4 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · SW1 KMR2 (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · I2C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35afdc&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [stemma_qt](../../navigation/functional_block/connector/i2c/stemma_qt/README.md) / [adafruit](../../navigation/functional_block/connector/i2c/stemma_qt/adafruit/README.md) / [adaf_35afdc](../../navigation/functional_block/connector/i2c/stemma_qt/adafruit/adaf_35afdc/README.md) | CONN1 STEMMA_I2C_QTRA (unmatched) · [JP2 HEADER-1X14](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_14_pin) |
| [B12 · Battery](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35afdc&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [adafruit](../../navigation/functional_block/connector/battery/adafruit/README.md) / [adaf_35afdc](../../navigation/functional_block/connector/battery/adafruit/adaf_35afdc/README.md) | X1 DNP (unmatched) |
| [B13 · SPI access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35afdc&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_35afdc](../../navigation/functional_block/connector/header/adafruit/adaf_35afdc/README.md) | [JP4 HEADER-1X14](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_14_pin) |
| [B14 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35afdc&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [adafruit](../../navigation/functional_block/connector/usb/adafruit/README.md) / [adaf_35afdc](../../navigation/functional_block/connector/usb/adafruit/adaf_35afdc/README.md) | X4 20329 (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35afdc&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_35afdc](../../navigation/functional_block/indicator/activity/adafruit/adaf_35afdc/README.md) | [D2 RED](https://oom.lt/electronic_led_0603_red) · [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B15 · Addressable led](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35afdc&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [adafruit](../../navigation/functional_block/indicator/addressable_led/adafruit/README.md) / [adaf_35afdc](../../navigation/functional_block/indicator/addressable_led/adafruit/adaf_35afdc/README.md) | LED2 WS2812B_SK6805_1515 (unmatched) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · ESP32-PICO-MINI-02MINI](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35afdc&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [esp32](../../navigation/functional_block/controller/microcontroller/esp32/README.md) / [adafruit](../../navigation/functional_block/controller/microcontroller/esp32/adafruit/README.md) / [adaf_35afdc](../../navigation/functional_block/controller/microcontroller/esp32/adafruit/adaf_35afdc/README.md) | X3 ESP32-PICO-MINI-02MINI (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35afdc&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_35afdc](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_35afdc/README.md) | [R8 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B9 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35afdc&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_35afdc_b9](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_35afdc_b9/README.md) | [R9 47K](https://oom.lt/electronic_resistor_0603_47000_ohm) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Buffer](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35afdc&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [buffer](../../navigation/functional_block/communication/buffer/README.md) / [adafruit](../../navigation/functional_block/communication/buffer/adafruit/README.md) / [adaf_35afdc](../../navigation/functional_block/communication/buffer/adafruit/adaf_35afdc/README.md) | IC1 74AHCT1G125DCKR (unmatched) |
| [B11 · Usb uart](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35afdc&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [adafruit](../../navigation/functional_block/communication/usb_uart/adafruit/README.md) / [adaf_35afdc](../../navigation/functional_block/communication/usb_uart/adafruit/adaf_35afdc/README.md) | IC4 CH9102F (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35afdc&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_35afdc](../../navigation/functional_block/input/switch/adafruit/adaf_35afdc/README.md) | SW2 KMR2 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP4 exposes SPI, EN and reset. Q5 connects RTS and DTR to GPIO0 and reset. SW2 instead reaches SW_I35. IC4 is marked CH9102F on a CP2102N symbol.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

21 blocks · 204 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Check IC4 CH9102F against CP2102N-24, Q5 dual NPN against dual MOSFET and IC1 AHCT against AHC before reuse.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B4) | I²C access + UART serial | Exposes D5_5V, D7, D12, D13, D14, D32, D33 and more · connects to X3 ESP32-PICO-MINI-02MINI / CONN1 STEMMA_I2C_QTRA |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B13) | SPI access | Access the synchronous serial bus · Exposes 3.3V, A0, A1, A2, A3, A4, A5 and more · connects to X3 ESP32-PICO-MINI-02MINI / R1 10K |
<!-- catalogue-blocks:end -->
