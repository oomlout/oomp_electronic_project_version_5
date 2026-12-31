# Adafruit Feather ESP32-C6

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_esp32_c6_feather_pcb_adafruit_feather_esp32_c6_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_esp32_c6_feather_pcb_adafruit_feather_esp32_c6_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **29 of 40 eligible references (72.5%)**. Those matches cover 13 distinct catalogue entries. The matcher excluded 125 other references. The PCB contains 117 footprints. The last render placed 24 component models. Check model coverage for U4, X1, X3, SW1, Q3, X2, U2, U3, U1, U5, CONN1, LED1, D4, SW2. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C6, C7, C8, C9, C11, C12 | 8 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C4, C10 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| CHG0 | 1 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D3 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_16_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2, R4, R5, R8, R10 | 6 | [`electronic_resistor_0603_5100_ohm`](https://oom.lt/electronic_resistor_0603_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3 | 1 | [`electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin`](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | placed |
| R6, R7, R12 | 3 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U3 | 1 | [`electronic_ic_power_management_battery_charger_ic_sot_23_5_microchip_mcp73831t_2aci_ot`](https://oom.lt/electronic_ic_power_management_battery_charger_ic_sot_23_5_microchip_mcp73831t_2aci_ot) | Catalogue order code or supplier number, footprint and pad count agree. | unmatched |
| U$31, U$32 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| X2 | 1 | [`electronic_ic_power_management_battery_fuel_gauge_tdfn_8_maxim_max17048g_plus_t10`](https://oom.lt/electronic_ic_power_management_battery_fuel_gauge_tdfn_8_maxim_max17048g_plus_t10) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |
| X3 | 1 | [`electronic_connector_usb_c_surface_mount_16_pin_korean_hroparts_elec_typec31m12`](https://oom.lt/electronic_connector_usb_c_surface_mount_16_pin_korean_hroparts_elec_typec31m12) | Catalogue order code or supplier number, footprint and pad count agree. | unmatched |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CONN1 | JST SH | JST_SH4_RA | Component family was inferred, but package size was not. |
| D4 | MBR540 | SOD-123 | Component family was inferred, but package size was not. |
| LED1 | WS2812B_3535FULL | LED3535_FULLPADS | Component family was inferred, but package size was not. |
| Q3 | DMG3415U | SOT23-R | Component family was inferred, but package size was not. |
| SW1 | KMR2 | BTN_RKB2_4.6X2.8 | No supported OOMP component family could be inferred. |
| SW2 | KMR2 | BTN_RKB2_4.6X2.8 | No supported OOMP component family could be inferred. |
| U1 | ESP32-C6-MINI_MINI | ESP32-PICO-MINI | No supported OOMP component family could be inferred. |
| U2 | AP2112/RT9080-3.3 | SOT23-5 | No supported OOMP component family could be inferred. |
| U4 | AHT20-F | LONGAN-IC_SNR6-1.0-3X3X1MM | No supported OOMP component family could be inferred. |
| U5 | AP2112/RT9080-3.3 | SOT23-5 | No supported OOMP component family could be inferred. |
| X1 | JSTPH | JSTPH2_BATT | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **482 DRC violations** (124 errors and 358 warnings) and **95 unconnected items**. 16 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-ESP32-C6-Feather-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f454df) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_esp32_c6_feather_pcb_adafruit_feather_esp32_c6_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu](../../navigation/board_pattern/mcu/README.md) / [esp32](../../navigation/board_pattern/mcu/esp32/README.md) / [example_0036](../board_pattern_mcu_esp32/example/example_0036/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit Feather ESP32 C6 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0973/README.md) · [SPI](../interface_digital_spi/example/example_0426/README.md) · [UART](../interface_digital_uart/example/example_0502/README.md) · [USB data](../interface_digital_usb/example/example_0343/README.md) |
| [Form factor](../form_factor/README.md) | [Feather controller](../form_factor_feather_controller/example/example_0038/README.md) |
| [Component role](../component_role/README.md) | [USB receptacle](../component_role_connector_usb_receptacle/example/example_0259/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0789/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0879/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0871/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0597/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0778/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0350/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0309/README.md) |

**Still to verify** · Check assembly for C6 module on PICO footprint, AP2112 or RT9080 regulator.

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Charger](#circuit-1) | [I²C · JST SH](#circuit-2) | [Resistor network](#circuit-3) | [Activity](#circuit-4) | [Microcontroller](#circuit-5) | [Linear regulator](#circuit-6) | [Linear regulator](#circuit-7) | [Environmental sensor](#circuit-8) | [Capacitor](#circuit-9) | [Diode](#circuit-10) | [Rail bias](#circuit-11) | [Resistor](#circuit-12) | [Transistor](#circuit-13) | [Fuel gauge](#circuit-14) | [Strap](#circuit-15) | [GPIO header](#circuit-16) | [Power · JST PH](#circuit-17) | [USB](#circuit-18) | [Status](#circuit-19) | [Switch](#circuit-20) | [3.3V rail bypass](#circuit-21) | [Reset bias](#circuit-22)

<a name="circuit-1"></a>
### Charger · U3 · MCP73831T-2ACI/OT

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Charger · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f454df&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [mcp73831](../../navigation/functional_block/battery/charger/mcp73831/README.md) / [example_0033](../functional_block_battery_charger_mcp73831/example/example_0033/README.md)<br>↳ Local bypass · C12 10uF · VBAT to GND (inferred, 1.63 mm) | [U3 MCP73831T-2ACI/OT](https://oom.lt/electronic_ic_power_management_battery_charger_ic_sot_23_5_microchip_mcp73831t_2aci_ot) · [R4 5.1K](https://oom.lt/electronic_resistor_0603_5100_ohm) |
| [B28 · Local bypass for U3 (inferred) · C12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f454df&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0771](../functional_block_power_supply_bypass/example/example_0771/README.md) | [C12 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-2"></a>
### I²C · JST SH · CONN1 · 4 pads · 1 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · I²C · JST SH · CONN1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f454df&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [stemma_qt](../../navigation/functional_block/connector/i2c/stemma_qt/README.md) / [example_0196](../functional_block_connector_i2c_stemma_qt/example/example_0196/README.md)<br>CONN1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [sh](../../navigation/functional_block/connector/i2c/jst/sh/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | CONN1 JST SH (unmatched) · [JP3 HEADER-1X12](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |

<a name="circuit-3"></a>
### Resistor network · R3 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Resistor network · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f454df&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0294](../functional_block_configuration_resistor_network/example/example_0294/README.md) | [R3 10K](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) |

<a name="circuit-4"></a>
### Activity · ORANGE · RED

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Activity · CHG0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f454df&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0335](../functional_block_indicator_activity/example/example_0335/README.md) | [CHG0 ORANGE](https://oom.lt/electronic_led_0603) · [R2 5.1K](https://oom.lt/electronic_resistor_0603_5100_ohm) |
| [B5 · Activity · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f454df&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0336](../functional_block_indicator_activity/example/example_0336/README.md) | [D3 RED](https://oom.lt/electronic_led_0603_red) · [R10 5.1K](https://oom.lt/electronic_resistor_0603_5100_ohm) |

<a name="circuit-5"></a>
### Microcontroller · U1 · ESP32-C6-MINI_MINI

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Microcontroller · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f454df&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [esp32](../../navigation/functional_block/controller/microcontroller/esp32/README.md) / [example_0032](../functional_block_controller_microcontroller_esp32/example/example_0032/README.md) | U1 ESP32-C6-MINI_MINI (unmatched) · [C10 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-6"></a>
### Linear regulator · U2 · AP2112/RT9080-3.3

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f454df&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [example_0026](../functional_block_power_supply_linear_regulator/example/example_0026/README.md)<br>↳ Output bypass · C1 10uF · 3.3V to GND<br>↳ Output bypass · C2 10uF · 3.3V to GND<br>↳ Output bypass · C8 10uF · 3.3V to GND | U2 AP2112/RT9080-3.3 (unmatched) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C8 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-7"></a>
### Linear regulator · U5 · AP2112/RT9080-3.3

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Linear regulator · U5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f454df&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [example_0027](../functional_block_power_supply_linear_regulator/example/example_0027/README.md) | U5 AP2112/RT9080-3.3 (unmatched) |

<a name="circuit-8"></a>
### Environmental sensor · U4 · AHT20-F

The sensor measures environmental conditions and makes the readings available to the host.

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Environmental sensor · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f454df&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [environmental](../../navigation/functional_block/sensor/environmental/README.md) / [aht20](../../navigation/functional_block/sensor/environmental/aht20/README.md) / [example_0003](../functional_block_sensor_environmental_aht20/example/example_0003/README.md) | U4 AHT20-F (unmatched) |

<a name="circuit-9"></a>
### Capacitor · 2 × 10uF · 1uF

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Capacitor · C11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f454df&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0563](../functional_block_analog_capacitor/example/example_0563/README.md) | [C11 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B11 · Capacitor · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f454df&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0564](../functional_block_analog_capacitor/example/example_0564/README.md) | [C6 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B12 · Capacitor · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f454df&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0565](../functional_block_analog_capacitor/example/example_0565/README.md) | [C4 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-10"></a>
### Diode · D4 · MBR540

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Diode · D4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f454df&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0289](../functional_block_analog_diode/example/example_0289/README.md) | D4 MBR540 (unmatched) |

<a name="circuit-11"></a>
### Rail bias · 2 × 100K · 2 × 5.1K

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Rail bias · R12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f454df&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0682](../functional_block_analog_rail_bias/example/example_0682/README.md) | [R12 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B15 · Rail bias · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f454df&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0683](../functional_block_analog_rail_bias/example/example_0683/README.md) | [R6 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B16 · Rail bias · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f454df&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0684](../functional_block_analog_rail_bias/example/example_0684/README.md) | [R5 5.1K](https://oom.lt/electronic_resistor_0603_5100_ohm) |
| [B17 · Rail bias · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f454df&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0685](../functional_block_analog_rail_bias/example/example_0685/README.md) | [R8 5.1K](https://oom.lt/electronic_resistor_0603_5100_ohm) |

<a name="circuit-12"></a>
### Resistor · R7 · 100K

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Resistor · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f454df&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0333](../functional_block_analog_resistor/example/example_0333/README.md) | [R7 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) |

<a name="circuit-13"></a>
### Transistor · Q3 · DMG3415U

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Transistor · Q3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f454df&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [example_0087](../functional_block_analog_transistor/example/example_0087/README.md) | Q3 DMG3415U (unmatched) |

<a name="circuit-14"></a>
### Fuel gauge · X2 · MAX17048/T

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Fuel gauge · X2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f454df&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [fuel_gauge](../../navigation/functional_block/battery/fuel_gauge/README.md) / [example_0009](../functional_block_battery_fuel_gauge/example/example_0009/README.md) | [X2 MAX17048/T](https://oom.lt/electronic_ic_power_management_battery_fuel_gauge_tdfn_8_maxim_max17048g_plus_t10) |

<a name="circuit-15"></a>
### Strap · SJ1 · SOLDERJUMPERCLOSED

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Strap · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f454df&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0396](../functional_block_configuration_strap/example/example_0396/README.md) | SJ1 SOLDERJUMPERCLOSED (unmatched) |

<a name="circuit-16"></a>
### GPIO header · JP1 · 16 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B22 · GPIO header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f454df&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1220](../functional_block_connector_header/example/example_1220/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP1 HEADER-1X16ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) |

<a name="circuit-17"></a>
### Power · JST PH · X1 · 2 pads · 2 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Power · JST PH · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f454df&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [example_0077](../functional_block_connector_jst/example/example_0077/README.md)<br>X1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [jst](../../navigation/functional_block/connector/power/jst/README.md) / [ph](../../navigation/functional_block/connector/power/jst/ph/README.md) / [2_mm](../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | X1 JSTPH (unmatched) |

<a name="circuit-18"></a>
### USB · X3 · USB C

| Circuit and taxonomy | Components |
|---|---|
| [B24 · USB · X3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f454df&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0161](../functional_block_connector_usb/example/example_0161/README.md) | [X3 USB C](https://oom.lt/electronic_connector_usb_c_surface_mount_16_pin_korean_hroparts_elec_typec31m12) |

<a name="circuit-19"></a>
### Status · LED1 · WS2812B_3535FULL

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B25 · Status · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f454df&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0351](../functional_block_indicator_status/example/example_0351/README.md) | LED1 WS2812B_3535FULL (unmatched) |

<a name="circuit-20"></a>
### Switch · 2 × KMR2

| Circuit and taxonomy | Components |
|---|---|
| [B26 · Switch · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f454df&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0403](../functional_block_input_switch/example/example_0403/README.md) | SW1 KMR2 (unmatched) |
| [B27 · Switch · SW2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f454df&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0404](../functional_block_input_switch/example/example_0404/README.md) | SW2 KMR2 (unmatched) |

<a name="circuit-21"></a>
### 3.3V rail bypass · 2 × 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B29 · 3.3V rail bypass · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f454df&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0772](../functional_block_power_supply_bypass/example/example_0772/README.md) | [C7 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B30 · 3.3V rail bypass · C9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f454df&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0773](../functional_block_power_supply_bypass/example/example_0773/README.md) | [C9 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-22"></a>
### Reset bias · R1 · 5.1K

| Circuit and taxonomy | Components |
|---|---|
| [B31 · Reset bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f454df&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0073](../functional_block_programming_reset_bias/example/example_0073/README.md) | [R1 5.1K](https://oom.lt/electronic_resistor_0603_5100_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

IO9 shares boot and pixel control. A2 and A3 appear on both rows. SJ1 can interrupt charging.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

31 blocks · 203 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Check assembly for C6 module on PICO footprint, AP2112 or RT9080 regulator.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B2) | Feather bus | SCL and SDA reach the controller. Other contacts expose GPIO, EN, VBAT and VBUS. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B22) | Feather serial I/O | SCK, MOSI, MISO, RX and TX reach the controller. A0 to A3 share the row with reset.  |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED1](oomp_normalized/presentation/functional_blocks.html#B25)

Input side · JP1.1, R6.1 (100K, other side C1.1, C2.1, C7.1, C8.1, C9.1, C10.1, JP1.14, JP1.15, R1.2, U1.3, U2.5), SW1.B, SW1.B', U1.23

Output side · no further contact on this net
<!-- catalogue-blocks:end -->
