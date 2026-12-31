# Adafruit Feather RP2040 USB Host

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_feather_rp2040_usb_host_pcb_adafruit_feather_rp2040_usb_host_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_feather_rp2040_usb_host_pcb_adafruit_feather_rp2040_usb_host_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **58 of 68 eligible references (85.3%)**. Those matches cover 24 distinct catalogue entries. The matcher excluded 153 other references. The PCB contains 142 footprints. The last render placed 48 component models. Check model coverage for Q3, U1, X2, D4, IC1, D3, LED1, SW1, R15, X1, SW2, IC2, Y1, R19, CONN1, U3, L1, X6. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C4, C5, C20, C28 | 5 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C3 | 2 | [`electronic_capacitor_0402_22_pico_farad`](https://oom.lt/electronic_capacitor_0402_22_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C6, C7, C9, C12, C13, C14, C18, C26, C27 | 9 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C8, C10, C11, C15, C17 | 5 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C19, C21, C22 | 3 | [`electronic_capacitor_0805_22_micro_farad`](https://oom.lt/electronic_capacitor_0805_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| CHG0 | 1 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| IC1 | 1 | [`electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040`](https://oom.lt/electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| IC2 | 1 | [`electronic_ic_power_management_boost_converter_adjustable_sot_563_texas_instruments_tps61023drlr`](https://oom.lt/electronic_ic_power_management_boost_converter_adjustable_sot_563_texas_instruments_tps61023drlr) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_16_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| L0 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| L2 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| Q3 | 1 | [`electronic_transistor_x2_dfn2015_3_mosfet_p_channel_enhancement_mode_16_volt_diodes_incorporated_dmg3415ufy4q_7`](https://oom.lt/electronic_transistor_x2_dfn2015_3_mosfet_p_channel_enhancement_mode_16_volt_diodes_incorporated_dmg3415ufy4q_7) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |
| R1, R2, R3, R4, R5, R7, R20 | 7 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R6, R11 | 2 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R8, R12, R13 | 3 | [`electronic_resistor_0402_5100_ohm`](https://oom.lt/electronic_resistor_0402_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R9, R10, R17, R18 | 4 | [`electronic_resistor_0402_22_ohm`](https://oom.lt/electronic_resistor_0402_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R14, R16 | 2 | [`electronic_resistor_0402_100000_ohm`](https://oom.lt/electronic_resistor_0402_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R15 | 1 | [`electronic_resistor_0402_732000_ohm`](https://oom.lt/electronic_resistor_0402_732000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | unmatched |
| SW1, SW2 | 2 | [`electronic_switch_tactile_surface_mount_ck_rkb2sjg250smtrlfs`](https://oom.lt/electronic_switch_tactile_surface_mount_ck_rkb2sjg250smtrlfs) | RKB2 contact map consistent, probable geometry. Representative family only. | unmatched |
| U2 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U3 | 1 | [`electronic_ic_power_management_battery_charger_ic_sot_23_5_microchip_mcp73831t_2aci_ot`](https://oom.lt/electronic_ic_power_management_battery_charger_ic_sot_23_5_microchip_mcp73831t_2aci_ot) | Catalogue order code or supplier number, footprint and pad count agree. | unmatched |
| U$31, U$32 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| X6 | 1 | [`electronic_connector_usb_c_surface_mount_16_pin_korean_hroparts_elec_typec31m12`](https://oom.lt/electronic_connector_usb_c_surface_mount_16_pin_korean_hroparts_elec_typec31m12) | Catalogue order code or supplier number, footprint and pad count agree. | unmatched |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CONN1 | STEMMA_I2C_QTRA | JST_SH4_RA | Component family was inferred, but package size was not. |
| D3 | 1N5819 | SOD-323_MINI | Component family was inferred, but package size was not. |
| D4 | PMEG2020AEA | SOD-323F | different land dimensions |
| L1 | 1uH | INDUCTOR_5045_SMALLTABS | Component family was inferred, but package size was not. |
| LED1 | WS2812B_SK6805_1515 | SK6805_1515 | Component family was inferred, but package size was not. |
| R19 | FUSE | 0805-NO | The component value could not be normalized into an OOMP ID. |
| U1 | 8MB QSPI | USON8_4X4 | No supported OOMP component family could be inferred. |
| X1 | JSTPH | JSTPH2_BATT | No supported OOMP component family could be inferred. |
| X2 | USB A | USB_HOST-SMT | No supported OOMP component family could be inferred. |
| Y1 | 12MHz/12pF | CRYSTAL_2.5X2 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **697 DRC violations** (382 errors and 315 warnings) and **97 unconnected items**. 23 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-Feather-RP2040-USB-Host-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=358d68) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_feather_rp2040_usb_host_pcb_adafruit_feather_rp2040_usb_host_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu](../../navigation/board_pattern/mcu/README.md) / [rp2040](../../navigation/board_pattern/mcu/rp2040/README.md) / [example_0008](../board_pattern_mcu_rp2040/example/example_0008/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit Feather RP2040 USB Host modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0227/README.md) · [SPI](../interface_digital_spi/example/example_0089/README.md) · [UART](../interface_digital_uart/example/example_0113/README.md) · [USB data](../interface_digital_usb/example/example_0078/README.md) · [SWD](../interface_programming_swd/example/example_0031/README.md) |
| [Form factor](../form_factor/README.md) | [Feather controller](../form_factor_feather_controller/example/example_0010/README.md) |
| [Connector standard](../connector_standard/README.md) | [STEMMA QT](../connector_standard_i2c_stemma_qt/example/example_0065/README.md) |
| [Component role](../component_role/README.md) | [USB-C CC termination resistor](../component_role_connector_usb_cc_termination_resistor/example/example_0025/README.md) · [USB receptacle](../component_role_connector_usb_receptacle/example/example_0062/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0131/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0201/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0134/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0175/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0072/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0071/README.md) |

[Crystal](#circuit-1) | [Flash](#circuit-2) | [USB Type C](#circuit-3) | [Charger](#circuit-4) | [Input](#circuit-5) | [Switching converter](#circuit-6) | [I²C · JST SH](#circuit-7) | [Activity](#circuit-8) | [Microcontroller](#circuit-9) | [Linear regulator](#circuit-10) | [Capacitor](#circuit-11) | [Resistor](#circuit-12) | [Power · JST PH](#circuit-13) | [GPIO header](#circuit-14) | [Addressable LED](#circuit-15) | [+3V3 rail bypass](#circuit-16) | [Reset](#circuit-17) | [Reset bias](#circuit-18) | [Test contacts](#circuit-19)

<a name="circuit-1"></a>
### Crystal · Y1 · 12MHz/12pF

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Crystal · Y1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=358d68&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0026](../functional_block_clock_crystal/example/example_0026/README.md) | Y1 12MHz/12pF (unmatched) · [C2 22pF](https://oom.lt/electronic_capacitor_0402_22_pico_farad) · [C3 22pF](https://oom.lt/electronic_capacitor_0402_22_pico_farad) · [R6 1K](https://oom.lt/electronic_resistor_0402_1000_ohm) |

<a name="circuit-2"></a>
### Flash · U1 · 8MB QSPI

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Flash · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=358d68&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [flash](../../navigation/functional_block/memory/flash/README.md) / [example_0016](../functional_block_memory_flash/example/example_0016/README.md) | U1 8MB QSPI (unmatched) · [R5 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) · [R11 1K](https://oom.lt/electronic_resistor_0402_1000_ohm) · D3 1N5819 (unmatched) · [SW2 RKB2](https://oom.lt/electronic_switch_tactile_surface_mount_ck_rkb2sjg250smtrlfs) |

<a name="circuit-3"></a>
### USB Type C · USB Type C · USB A

| Circuit and taxonomy | Components |
|---|---|
| [B3 · USB Type C · X6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=358d68&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0031](../functional_block_connector_usb/example/example_0031/README.md) | [X6 USB Type C](https://oom.lt/electronic_connector_usb_c_surface_mount_16_pin_korean_hroparts_elec_typec31m12) · [R9 22 ohm](https://oom.lt/electronic_resistor_0402_22_ohm) · [R10 22 ohm](https://oom.lt/electronic_resistor_0402_22_ohm) · [R12 5.1K](https://oom.lt/electronic_resistor_0402_5100_ohm) · [R13 5.1K](https://oom.lt/electronic_resistor_0402_5100_ohm) |
| [B7 · USB host port · X2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=358d68&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0032](../functional_block_connector_usb/example/example_0032/README.md) | X2 USB A (unmatched) · [R17 22 ohm](https://oom.lt/electronic_resistor_0402_22_ohm) · [R18 22 ohm](https://oom.lt/electronic_resistor_0402_22_ohm) · R19 FUSE (unmatched) |

<a name="circuit-4"></a>
### Charger · U3 · MCP73831T-2ACI/OT

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Charger · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=358d68&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [mcp73831](../../navigation/functional_block/battery/charger/mcp73831/README.md) / [example_0010](../functional_block_battery_charger_mcp73831/example/example_0010/README.md)<br>↳ Local bypass · C20 10uF/16V · VBAT to GND | [U3 MCP73831T-2ACI/OT](https://oom.lt/electronic_ic_power_management_battery_charger_ic_sot_23_5_microchip_mcp73831t_2aci_ot) · [R8 5.1K](https://oom.lt/electronic_resistor_0402_5100_ohm) · [C20 10uF/16V](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-5"></a>
### Input · Q3 · DMG3415UFY

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Input · Q3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=358d68&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [input](../../navigation/functional_block/power_supply/input/README.md) / [example_0001](../functional_block_power_supply_input/example/example_0001/README.md) | [Q3 DMG3415UFY](https://oom.lt/electronic_transistor_x2_dfn2015_3_mosfet_p_channel_enhancement_mode_16_volt_diodes_incorporated_dmg3415ufy4q_7) · [D4 PMEG2020AEA](https://oom.lt/electronic_diode_schottky_sod_323_nexperia_pmeg2020aea_115) (candidate) · [R4 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |

<a name="circuit-6"></a>
### Switching converter · IC2 · TPS61023

A switching converter changes the supply voltage.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Switching converter · IC2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=358d68&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [boost](../../navigation/functional_block/power_supply/switching_converter/boost/README.md) / [tps61023](../../navigation/functional_block/power_supply/switching_converter/boost/tps61023/README.md) / [example_0001](../functional_block_power_supply_switching_converter_boost_tps61023/example/example_0001/README.md)<br>↳ Input bypass · C21 22uF · VHI to GND<br>↳ Input bypass · C27 0.1uF · VHI to GND<br>↳ Input bypass · C28 10uF/16V · VHI to GND<br>↳ Output bypass · C19 22uF · 5.0V to GND<br>↳ Output bypass · C22 22uF · 5.0V to GND<br>↳ Output bypass · C26 0.1uF · 5.0V to GND | [IC2 TPS61023](https://oom.lt/electronic_ic_power_management_boost_converter_adjustable_sot_563_texas_instruments_tps61023drlr) · L1 1uH (unmatched) · [C19 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) · [C21 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) · [C22 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) · [C26 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C27 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C28 10uF/16V](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [R14 100K](https://oom.lt/electronic_resistor_0402_100000_ohm) · [R15 732K](https://oom.lt/electronic_resistor_0402_732000_ohm) · [R16 100K](https://oom.lt/electronic_resistor_0402_100000_ohm) |

<a name="circuit-7"></a>
### I²C · JST SH · CONN1 · 4 pads · 1 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B8 · I²C · JST SH · CONN1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=358d68&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [stemma_qt](../../navigation/functional_block/connector/i2c/stemma_qt/README.md) / [example_0066](../functional_block_connector_i2c_stemma_qt/example/example_0066/README.md)<br>CONN1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [sh](../../navigation/functional_block/connector/i2c/jst/sh/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | CONN1 STEMMA_I2C_QTRA (unmatched) · [JP3 HEADER-1X12](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |

<a name="circuit-8"></a>
### Activity · GREEN · ORANGE + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Activity · L2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=358d68&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0073](../functional_block_indicator_activity/example/example_0073/README.md) | [L2 GREEN](https://oom.lt/electronic_led_0603_green) · [R20 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B10 · Activity · CHG0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=358d68&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0328](../functional_block_indicator_activity/example/example_0328/README.md) | [CHG0 ORANGE](https://oom.lt/electronic_led_0603) · [R2 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B11 · Activity · L0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=358d68&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0329](../functional_block_indicator_activity/example/example_0329/README.md) | [L0 RED](https://oom.lt/electronic_led_0603_red) · [R7 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |

<a name="circuit-9"></a>
### Microcontroller · IC1 · RP2040_QFN56

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Microcontroller · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=358d68&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [rp2040](../../navigation/functional_block/controller/microcontroller/rp2040/README.md) / [example_0008](../functional_block_controller_microcontroller_rp2040/example/example_0008/README.md)<br>↳ Local bypass · C18 0.1uF · 1.2V to GND<br>↳ Local bypass · C6 0.1uF · 1.2V to GND<br>↳ Local bypass · C7 0.1uF · 1.2V to GND<br>↳ Local bypass · C8 1uF/25V · 1.2V to GND | [IC1 RP2040_QFN56](https://oom.lt/electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040) · [C13 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C18 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C6 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C7 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C8 1uF/25V](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |

<a name="circuit-10"></a>
### Linear regulator · U2 · RT9080-3.3

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=358d68&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [rt9080](../../navigation/functional_block/power_supply/linear_regulator/rt9080/README.md) / [example_0008](../functional_block_power_supply_linear_regulator_rt9080/example/example_0008/README.md)<br>↳ Output bypass · C15 1uF/25V · +3V3 to GND<br>↳ Output bypass · C4 10uF/16V · +3V3 to GND | [U2 RT9080-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33) · [C4 10uF/16V](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C15 1uF/25V](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |

<a name="circuit-11"></a>
### Capacitor · C1 · 10uF/16V

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Capacitor · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=358d68&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0539](../functional_block_analog_capacitor/example/example_0539/README.md) | [C1 10uF/16V](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-12"></a>
### Resistor · R3 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Resistor · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=358d68&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0138](../functional_block_analog_resistor/example/example_0138/README.md) | [R3 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |

<a name="circuit-13"></a>
### Power · JST PH · X1 · 2 pads · 2 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Power · JST PH · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=358d68&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [example_0014](../functional_block_connector_battery/example/example_0014/README.md)<br>X1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [jst](../../navigation/functional_block/connector/power/jst/README.md) / [ph](../../navigation/functional_block/connector/power/jst/ph/README.md) / [2_mm](../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | X1 JSTPH (unmatched) |

<a name="circuit-14"></a>
### GPIO header · JP1 · 16 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B17 · GPIO header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=358d68&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1257](../functional_block_connector_header/example/example_1257/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP1 HEADER-1X16ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) |

<a name="circuit-15"></a>
### Addressable LED · LED1 · WS2812B_SK6805_1515

The LED receives colour and brightness data through its control input.

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Addressable LED · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=358d68&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [example_0011](../functional_block_indicator_addressable_led/example/example_0011/README.md) | LED1 WS2812B_SK6805_1515 (unmatched) |

<a name="circuit-16"></a>
### +3V3 rail bypass · 3 × 0.1uF · 3 × 1uF/25V + 1 more

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B19 · +3V3 rail bypass · C12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=358d68&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0155](../functional_block_power_supply_bypass/example/example_0155/README.md) | [C12 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B20 · +3V3 rail bypass · C14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=358d68&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0155](../functional_block_power_supply_bypass/example/example_0155/README.md) | [C14 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B21 · +3V3 rail bypass · C9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=358d68&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0155](../functional_block_power_supply_bypass/example/example_0155/README.md) | [C9 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B22 · +3V3 rail bypass · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=358d68&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0759](../functional_block_power_supply_bypass/example/example_0759/README.md) | [C5 10uF/16V](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B23 · +3V3 rail bypass · C10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=358d68&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0760](../functional_block_power_supply_bypass/example/example_0760/README.md) | [C10 1uF/25V](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B24 · +3V3 rail bypass · C11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=358d68&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0760](../functional_block_power_supply_bypass/example/example_0760/README.md) | [C11 1uF/25V](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B25 · +3V3 rail bypass · C17](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=358d68&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0760](../functional_block_power_supply_bypass/example/example_0760/README.md) | [C17 1uF/25V](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |

<a name="circuit-17"></a>
### Reset · SW1 · RKB2

| Circuit and taxonomy | Components |
|---|---|
| [B26 · Reset · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=358d68&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0037](../functional_block_programming_reset/example/example_0037/README.md) | [SW1 RKB2](https://oom.lt/electronic_switch_tactile_surface_mount_ck_rkb2sjg250smtrlfs) |

<a name="circuit-18"></a>
### Reset bias · R1 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B27 · Reset bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=358d68&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0010](../functional_block_programming_reset_bias/example/example_0010/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |

<a name="circuit-19"></a>
### Test contacts · 2 × TPB1,27 · TESTPOINTROUND1.5MMNO

| Circuit and taxonomy | Components |
|---|---|
| [B28 · Test contacts · TP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=358d68&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0051](../functional_block_test_contact/example/example_0051/README.md) | TP3 TESTPOINTROUND1.5MMNO (unmatched) |
| [B29 · Test contacts · D+1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=358d68&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0140](../functional_block_test_contact/example/example_0140/README.md) | D+1 TPB1,27 (unmatched) |
| [B30 · Test contacts · D-1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=358d68&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0141](../functional_block_test_contact/example/example_0141/README.md) | D-1 TPB1,27 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

X2 uses USBH_D+/- and the boost through R19 marked FUSE. No fuse rating established. X6 has a separate USB pair. USBBOOT reaches QSPI_CS via D3 and R11. D+1 and D-1 are test points.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

30 blocks · 256 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B8) | Feather power row | GPIO D5/6/9-13 plus SCL/SDA shared with CONN1. Access VBAT, VBUS and regulator EN. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B17) | Feather signal row | Reach RP2040 A0-3, RX/TX, SCK/MOSI/MISO, D4/24/25, reset, +3V3 and ground. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED1](oomp_normalized/presentation/functional_blocks.html#B18)

Input side · IC1.32

Output side · no further contact on this net
<!-- catalogue-blocks:end -->
