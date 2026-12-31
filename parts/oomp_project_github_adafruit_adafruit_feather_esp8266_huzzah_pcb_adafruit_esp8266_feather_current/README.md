# Adafruit ESP8266 Feather

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_feather_esp8266_huzzah_pcb_adafruit_esp8266_feather_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_feather_esp8266_huzzah_pcb_adafruit_esp8266_feather_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **26 of 32 eligible references (81.2%)**. Those matches cover 14 distinct catalogue entries. The matcher excluded 42 other references. The PCB contains 42 footprints. The last render placed 18 component models. Check model coverage for IC1, X1, CHG0, U2, D3, U3, X2, X4, SW2, D4, Q1, Q2. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2, C3, C6, C8 | 4 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C7 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| CHG0 | 1 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| D3 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| IC1 | 1 | [`electronic_ic_interface_usb_to_uart_qfn_24_silicon_labs_cp2104_f03_gmr`](https://oom.lt/electronic_ic_interface_usb_to_uart_qfn_24_silicon_labs_cp2104_f03_gmr) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_16_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R3, R4, R5, R7, R8, R9 | 7 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R10, R11 | 3 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R6 | 1 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| SW2 | 1 | [`electronic_switch_tactile_surface_mount_ck_kmr221nglfs`](https://oom.lt/electronic_switch_tactile_surface_mount_ck_kmr221nglfs) | KMR2 contact map consistent, probable geometry. Representative family only. | unmatched |
| U3 | 1 | [`electronic_ic_power_management_battery_charger_ic_sot_23_5_microchip_mcp73831t_2aci_ot`](https://oom.lt/electronic_ic_power_management_battery_charger_ic_sot_23_5_microchip_mcp73831t_2aci_ot) | Catalogue order code or supplier number, footprint and pad count agree. | unmatched |
| U$31, U$32 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| X4 | 1 | [`electronic_connector_micro_usb_surface_mount_5_pin_right_angle_4ucon_20329`](https://oom.lt/electronic_connector_micro_usb_surface_mount_5_pin_right_angle_4ucon_20329) | 4UCONN-20329 contact map consistent, probable geometry. Representative family only. | unmatched |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D4 | MBR120 | SOD-123 | Component family was inferred, but package size was not. |
| Q1 | mmbt2222 | SOT23-3 | Component family was inferred, but package size was not. |
| Q2 | mmbt2222 | SOT23-3 | Component family was inferred, but package size was not. |
| U2 | SPX3819 | SOT23-5 | No supported OOMP component family could be inferred. |
| X1 | JSTPH | JSTPH2 | No supported OOMP component family could be inferred. |
| X2 | ESP-12 | ESP-12E | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **402 DRC violations** (70 errors and 332 warnings) and **30 unconnected items**. 12 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-Feather-ESP8266-HUZZAH-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3a917) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_feather_esp8266_huzzah_pcb_adafruit_esp8266_feather_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu](../../navigation/board_pattern/mcu/README.md) / [esp8266](../../navigation/board_pattern/mcu/esp8266/README.md) / [example_0002](../board_pattern_mcu_esp8266/example/example_0002/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit ESP8266 Feather modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0653/README.md) · [SPI](../interface_digital_spi/example/example_0281/README.md) · [UART](../interface_digital_uart/example/example_0339/README.md) |
| [Form factor](../form_factor/README.md) | [Feather controller](../form_factor_feather_controller/example/example_0027/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0527/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0589/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0589/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0390/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0516/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0228/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0202/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Boot](#circuit-1) | [Charger](#circuit-2) | [Usb uart](#circuit-3) | [Activity](#circuit-4) | [Microcontroller](#circuit-5) | [Linear regulator](#circuit-6) | [Diode](#circuit-7) | [Pulldown](#circuit-8) | [Pullup](#circuit-9) | [Power · JST PH](#circuit-10) | [GPIO header](#circuit-11) | [USB](#circuit-12) | [VBAT rail bypass](#circuit-13) | [VBUS rail bypass](#circuit-14) | [Enable](#circuit-15) | [Reset](#circuit-16) | [Reset bias](#circuit-17)

<a name="circuit-1"></a>
### Boot · Q1 · mmbt2222

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Boot · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3a917&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [boot](../../navigation/functional_block/programming/boot/README.md) / [example_0015](../functional_block_programming_boot/example/example_0015/README.md) | Q1 mmbt2222 (unmatched) · [R4 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · Q2 mmbt2222 (unmatched) · [R5 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-2"></a>
### Charger · U3 · MCP73831T-2ACI/OT

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Charger · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3a917&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [example_0018](../functional_block_battery_charger/example/example_0018/README.md) | [U3 MCP73831T-2ACI/OT](https://oom.lt/electronic_ic_power_management_battery_charger_ic_sot_23_5_microchip_mcp73831t_2aci_ot) · [R8 10K\](https://oom.lt/electronic_resistor_0603_10000_ohm) · SJ1 SOLDERJUMPER_CLOSED (unmatched) |

<a name="circuit-3"></a>
### Usb uart · IC1 · CP2104

A USB-to-UART bridge connects a computer to a serial data interface.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Usb uart · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3a917&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [cp2104](../../navigation/functional_block/communication/usb_uart/cp2104/README.md) / [example_0007](../functional_block_communication_usb_uart_cp2104/example/example_0007/README.md)<br>↳ Local bypass · C7 1uF · 3.3V to GND (inferred, 1.96 mm) | [IC1 CP2104](https://oom.lt/electronic_ic_interface_usb_to_uart_qfn_24_silicon_labs_cp2104_f03_gmr) · [R11 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B18 · Local bypass for IC1 (inferred) · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3a917&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0752](../functional_block_power_supply_bypass/example/example_0752/README.md) | [C7 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-4"></a>
### Activity · ORANGE · RED

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Activity · CHG0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3a917&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0227](../functional_block_indicator_activity/example/example_0227/README.md) | [CHG0 ORANGE](https://oom.lt/electronic_led_0805) · [R2 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B5 · Activity · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3a917&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0228](../functional_block_indicator_activity/example/example_0228/README.md) | [D3 RED](https://oom.lt/electronic_led_0805_red) · [R10 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-5"></a>
### Microcontroller · X2 · ESP-12

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Microcontroller · X2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3a917&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [esp8266](../../navigation/functional_block/controller/microcontroller/esp8266/README.md) / [example_0001](../functional_block_controller_microcontroller_esp8266/example/example_0001/README.md) | X2 ESP-12 (unmatched) |

<a name="circuit-6"></a>
### Linear regulator · U2 · SPX3819

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3a917&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [spx3819](../../navigation/functional_block/power_supply/linear_regulator/spx3819/README.md) / [example_0002](../functional_block_power_supply_linear_regulator_spx3819/example/example_0002/README.md)<br>↳ Output bypass · C2 10uF · 3.3V to GND<br>↳ Output bypass · C8 10µF · 3.3V to GND | U2 SPX3819 (unmatched) · [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C8 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-7"></a>
### Diode · D4 · MBR120

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Diode · D4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3a917&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0206](../functional_block_analog_diode/example/example_0206/README.md) | D4 MBR120 (unmatched) |

<a name="circuit-8"></a>
### Pulldown · R6 · 4.7K

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Pulldown · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3a917&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pulldown](../../navigation/functional_block/configuration/pulldown/README.md) / [example_0006](../functional_block_configuration_pulldown/example/example_0006/README.md) | [R6 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) |

<a name="circuit-9"></a>
### Pullup · 2 × 10K

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Pullup · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3a917&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pullup](../../navigation/functional_block/configuration/pullup/README.md) / [example_0022](../functional_block_configuration_pullup/example/example_0022/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B11 · Pullup · R9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3a917&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pullup](../../navigation/functional_block/configuration/pullup/README.md) / [example_0023](../functional_block_configuration_pullup/example/example_0023/README.md) | [R9 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-10"></a>
### Power · JST PH · X1 · 2 pads · 2 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Power · JST PH · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3a917&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [example_0013](../functional_block_connector_battery/example/example_0013/README.md)<br>X1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [jst](../../navigation/functional_block/connector/power/jst/README.md) / [ph](../../navigation/functional_block/connector/power/jst/ph/README.md) / [2_mm](../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | X1 JSTPH (unmatched) |

<a name="circuit-11"></a>
### GPIO header · 12 pads · 2.54 mm · 16 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B13 · GPIO header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3a917&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0795](../functional_block_connector_header/example/example_0795/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP3 HEADER-1X12](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |
| [B14 · GPIO header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3a917&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0796](../functional_block_connector_header/example/example_0796/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP1 HEADER-1X16ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) |

<a name="circuit-12"></a>
### USB · X4 · 20329

| Circuit and taxonomy | Components |
|---|---|
| [B15 · USB · X4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3a917&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0115](../functional_block_connector_usb/example/example_0115/README.md) | [X4 20329](https://oom.lt/electronic_connector_micro_usb_surface_mount_5_pin_right_angle_4ucon_20329) |

<a name="circuit-13"></a>
### VBAT rail bypass · C3 · 10µF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B16 · VBAT rail bypass · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3a917&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0578](../functional_block_power_supply_bypass/example/example_0578/README.md) | [C3 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-14"></a>
### VBUS rail bypass · C6 · 10µF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B17 · VBUS rail bypass · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3a917&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0579](../functional_block_power_supply_bypass/example/example_0579/README.md) | [C6 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-15"></a>
### Enable · R7 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Enable · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3a917&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [enable](../../navigation/functional_block/power_supply/enable/README.md) / [example_0011](../functional_block_power_supply_enable/example/example_0011/README.md) | [R7 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-16"></a>
### Reset · SW2 · KMR2

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Reset · SW2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3a917&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0059](../functional_block_programming_reset/example/example_0059/README.md) | [SW2 KMR2](https://oom.lt/electronic_switch_tactile_surface_mount_ck_kmr221nglfs) |

<a name="circuit-17"></a>
### Reset bias · R3 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Reset bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3a917&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0048](../functional_block_programming_reset_bias/example/example_0048/README.md) | [R3 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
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
