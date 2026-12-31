# Adafruit ItsyBitsy ESP32

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_itsy_bitsy_esp32_pcb_adafruit_itsy_bitsy_esp32_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_itsy_bitsy_esp32_pcb_adafruit_itsy_bitsy_esp32_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **26 of 36 eligible references (72.2%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 95 other references. The PCB contains 87 footprints. The last render placed 23 component models. Check model coverage for E$1, CONN1, X4, SW2, X3, LED2, SW1, D1, Q5, D3, IC1, IC4, E$2.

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
| X4 | 1 | [`electronic_connector_micro_usb_surface_mount_5_pin_right_angle_4ucon_20329`](https://oom.lt/electronic_connector_micro_usb_surface_mount_5_pin_right_angle_4ucon_20329) | 4UCONN-20329 contact map consistent, probable geometry. Representative family only. | unmatched |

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

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **298 DRC violations** (176 errors and 122 warnings) and **60 unconnected items**. 15 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-ItsyBitsy-ESP32-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35afdc) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_itsy_bitsy_esp32_pcb_adafruit_itsy_bitsy_esp32_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu](../../navigation/board_pattern/mcu/README.md) / [esp32](../../navigation/board_pattern/mcu/esp32/README.md) / [example_0010](../board_pattern_mcu_esp32/example/example_0010/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit Itsy Bitsy ESP32 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0228/README.md) · [SPI](../interface_digital_spi/example/example_0090/README.md) · [UART](../interface_digital_uart/example/example_0114/README.md) · [USB data](../interface_digital_usb/example/example_0079/README.md) |
| [Connector standard](../connector_standard/README.md) | [STEMMA QT](../connector_standard_i2c_stemma_qt/example/example_0066/README.md) |
| [Component role](../component_role/README.md) | [USB receptacle](../component_role_connector_usb_receptacle/example/example_0063/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0169/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0197/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0133/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0202/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0135/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0177/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0073/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0072/README.md) |

**Still to verify** · Check IC4 CH9102F against CP2102N-24, Q5 dual NPN against dual MOSFET and IC1 AHCT against AHC before reuse.

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Diode or](#circuit-1) | [Voltage sense](#circuit-2) | [Boot](#circuit-3) | [I²C · JST SH](#circuit-4) | [Activity](#circuit-5) | [Microcontroller](#circuit-6) | [Linear regulator](#circuit-7) | [Rail bias](#circuit-8) | [Buffer](#circuit-9) | [Usb uart](#circuit-10) | [Power · JST PH](#circuit-11) | [SPI header](#circuit-12) | [USB](#circuit-13) | [Addressable LED](#circuit-14) | [Switch](#circuit-15) | [VBUS rail bypass](#circuit-16) | [3.45V rail bypass](#circuit-17) | [3.3V rail bypass](#circuit-18) | [Enable](#circuit-19)

<a name="circuit-1"></a>
### Diode or · D1 · BAT20J

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Diode or · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35afdc&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [diode_or](../../navigation/functional_block/power_supply/diode_or/README.md) / [example_0005](../functional_block_power_supply_diode_or/example/example_0005/README.md) | [D1 BAT20J](https://oom.lt/electronic_diode_schottky_sod_323_infineon_bat20j) · [D3 BAT20J](https://oom.lt/electronic_diode_schottky_sod_323_infineon_bat20j) |

<a name="circuit-2"></a>
### Voltage sense · R5 · 20K

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Voltage sense · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35afdc&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [voltage_sense](../../navigation/functional_block/power_supply/voltage_sense/README.md) / [example_0002](../functional_block_power_supply_voltage_sense/example/example_0002/README.md) | [R5 20K](https://oom.lt/electronic_resistor_0603_20000_ohm) · [R3 47K](https://oom.lt/electronic_resistor_0603_47000_ohm) |

<a name="circuit-3"></a>
### Boot · Q5 · DUAL NPN

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Boot · Q5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35afdc&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [boot](../../navigation/functional_block/programming/boot/README.md) / [example_0004](../functional_block_programming_boot/example/example_0004/README.md) | Q5 DUAL NPN (unmatched) · [R6 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R7 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [C14 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [R4 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · SW1 KMR2 (unmatched) |

<a name="circuit-4"></a>
### I²C · JST SH · CONN1 · 4 pads · 1 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · I²C · JST SH · CONN1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35afdc&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [stemma_qt](../../navigation/functional_block/connector/i2c/stemma_qt/README.md) / [example_0048](../functional_block_connector_i2c_stemma_qt/example/example_0048/README.md)<br>CONN1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [sh](../../navigation/functional_block/connector/i2c/jst/sh/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | CONN1 STEMMA_I2C_QTRA (unmatched) · [JP2 HEADER-1X14](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_14_pin) |

<a name="circuit-5"></a>
### Activity · D2 · RED

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Activity · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35afdc&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0074](../functional_block_indicator_activity/example/example_0074/README.md) | [D2 RED](https://oom.lt/electronic_led_0603_red) · [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-6"></a>
### Microcontroller · X3 · ESP32-PICO-MINI-02MINI

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Microcontroller · X3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35afdc&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [esp32](../../navigation/functional_block/controller/microcontroller/esp32/README.md) / [example_0006](../functional_block_controller_microcontroller_esp32/example/example_0006/README.md) | X3 ESP32-PICO-MINI-02MINI (unmatched) |

<a name="circuit-7"></a>
### Linear regulator · U2 · RT9080-3.3

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35afdc&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [rt9080](../../navigation/functional_block/power_supply/linear_regulator/rt9080/README.md) / [example_0002](../functional_block_power_supply_linear_regulator_rt9080/example/example_0002/README.md)<br>↳ Input bypass · C7 10uF · VHI to GND<br>↳ Output bypass · C1 10uF · 3.3V to GND<br>↳ Output bypass · C3 1uF · 3.3V to GND<br>↳ Output bypass · C5 10uF · 3.3V to GND<br>↳ Output bypass · C8 10uF · 3.3V to GND | [U2 RT9080-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C5 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C7 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C8 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C3 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-8"></a>
### Rail bias · 10K · 47K

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Rail bias · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35afdc&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0168](../functional_block_analog_rail_bias/example/example_0168/README.md) | [R8 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B9 · Rail bias · R9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35afdc&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0169](../functional_block_analog_rail_bias/example/example_0169/README.md) | [R9 47K](https://oom.lt/electronic_resistor_0603_47000_ohm) |

<a name="circuit-9"></a>
### Buffer · IC1 · 74AHCT1G125DCKR

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Buffer · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35afdc&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [buffer](../../navigation/functional_block/communication/buffer/README.md) / [example_0003](../functional_block_communication_buffer/example/example_0003/README.md) | IC1 74AHCT1G125DCKR (unmatched) |

<a name="circuit-10"></a>
### Usb uart · IC4 · CH9102F

A USB-to-UART bridge connects a computer to a serial data interface.

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Usb uart · IC4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35afdc&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [example_0001](../functional_block_communication_usb_uart/example/example_0001/README.md)<br>↳ Local bypass · C22 0.1uF · 3.45V to GND (inferred, 2.64 mm) | IC4 CH9102F (unmatched) |
| [B18 · Local bypass for IC4 (inferred) · C22](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35afdc&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0271](../functional_block_power_supply_bypass/example/example_0271/README.md) | [C22 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-11"></a>
### Power · JST PH · X1 · 2 pads · 2 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Power · JST PH · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35afdc&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [example_0010](../functional_block_connector_battery/example/example_0010/README.md)<br>X1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [jst](../../navigation/functional_block/connector/power/jst/README.md) / [ph](../../navigation/functional_block/connector/power/jst/ph/README.md) / [2_mm](../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | X1 DNP (unmatched) |

<a name="circuit-12"></a>
### SPI header · JP4 · 14 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B13 · SPI header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35afdc&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0310](../functional_block_connector_header/example/example_0310/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | [JP4 HEADER-1X14](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_14_pin) |

<a name="circuit-13"></a>
### USB · X4 · 20329

| Circuit and taxonomy | Components |
|---|---|
| [B14 · USB · X4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35afdc&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0033](../functional_block_connector_usb/example/example_0033/README.md) | [X4 20329](https://oom.lt/electronic_connector_micro_usb_surface_mount_5_pin_right_angle_4ucon_20329) |

<a name="circuit-14"></a>
### Addressable LED · LED2 · WS2812B_SK6805_1515

The LED receives colour and brightness data through its control input.

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Addressable LED · LED2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35afdc&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [example_0012](../functional_block_indicator_addressable_led/example/example_0012/README.md) | LED2 WS2812B_SK6805_1515 (unmatched) |

<a name="circuit-15"></a>
### Switch · SW2 · KMR2

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Switch · SW2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35afdc&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0110](../functional_block_input_switch/example/example_0110/README.md) | SW2 KMR2 (unmatched) |

<a name="circuit-16"></a>
### VBUS rail bypass · C15 · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B17 · VBUS rail bypass · C15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35afdc&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0270](../functional_block_power_supply_bypass/example/example_0270/README.md) | [C15 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-17"></a>
### 3.45V rail bypass · C10 · 1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B19 · 3.45V rail bypass · C10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35afdc&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0272](../functional_block_power_supply_bypass/example/example_0272/README.md) | [C10 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-18"></a>
### 3.3V rail bypass · C4 · 1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B20 · 3.3V rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35afdc&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0273](../functional_block_power_supply_bypass/example/example_0273/README.md) | [C4 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-19"></a>
### Enable · R1 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Enable · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35afdc&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [enable](../../navigation/functional_block/power_supply/enable/README.md) / [example_0004](../functional_block_power_supply_enable/example/example_0004/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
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
