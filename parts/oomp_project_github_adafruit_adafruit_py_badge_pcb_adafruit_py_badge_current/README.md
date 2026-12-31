# Adafruit PyBadge

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_py_badge_pcb_adafruit_py_badge_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_py_badge_pcb_adafruit_py_badge_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **51 of 82 eligible references (62.2%)**. Those matches cover 25 distinct catalogue entries. The matcher excluded 114 other references. The PCB contains 96 footprints. The last render placed 38 component models. Check model coverage for IC1, Q1, U$24, SP1, NEOPIX0, Q2, U4, SW11, D4, IC2, SW1, SENSE0, U$13, D1, Q4, D2, FB1, X2, X3, L0, U1, U3, MS1, X1, I2C0, CHG0, LED5, START0, UP0, RIGHT0, LEFT0, DOWN0, LCD1, LED3, B0, LED2, LED4, SELECT0, A0, LED1. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C4, C7, C12, C13, C19 | 7 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3, C5, C6, C8, C10, C11, C14, C15, C16, C18 | 10 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C9, C17 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| CHG0 | 1 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| D4 | 1 | [`electronic_diode_schottky_sod_123_onsemi_mbr0540`](https://oom.lt/electronic_diode_schottky_sod_123_onsemi_mbr0540) | Catalogue order code or supplier number, footprint and pad count agree. | unmatched |
| IC2 | 1 | [`electronic_ic_audio_mono_class_d_amplifier_sot_23_6_diodes_incorporated_pam8301aaf`](https://oom.lt/electronic_ic_audio_mono_class_d_amplifier_sot_23_6_diodes_incorporated_pam8301aaf) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |
| IC4 | 1 | [`electronic_sensor_accelerometer_lga_16_st_lis3dhtr`](https://oom.lt/electronic_sensor_accelerometer_lga_16_st_lis3dhtr) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| L0 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| Q3 | 1 | [`electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138`](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| Q4 | 1 | [`electronic_transistor_sot_363_6_mosfet_n_channel_dual`](https://oom.lt/electronic_transistor_sot_363_6_mosfet_n_channel_dual) | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| R1, R10, R11 | 3 | [`electronic_resistor_array_4_x_0603_convex_100000_ohm_8_pin`](https://oom.lt/electronic_resistor_array_4_x_0603_convex_100000_ohm_8_pin) | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | placed |
| R2, R5, R6 | 3 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R14, R15 | 3 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4 | 1 | [`electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin`](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | placed |
| R7 | 1 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R8 | 1 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R12 | 1 | [`electronic_resistor_0603_47000_ohm`](https://oom.lt/electronic_resistor_0603_47000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R16 | 1 | [`electronic_resistor_0603_10_ohm`](https://oom.lt/electronic_resistor_0603_10_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R17, R19 | 2 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| SW11 | 1 | [`electronic_switch_slide_surface_mount_spdt_alps_alpine_ssss811101`](https://oom.lt/electronic_switch_slide_surface_mount_spdt_alps_alpine_ssss811101) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |
| U1 | 1 | [`electronic_ic_memory_serial_nor_flash_16_megabit_soic_8_208_mil_gigadevice_gd25q16csigr`](https://oom.lt/electronic_ic_memory_serial_nor_flash_16_megabit_soic_8_208_mil_gigadevice_gd25q16csigr) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |
| U2 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U3 | 1 | [`electronic_ic_power_management_battery_charger_ic_sot_23_5_microchip_mcp73831t_2aci_ot`](https://oom.lt/electronic_ic_power_management_battery_charger_ic_sot_23_5_microchip_mcp73831t_2aci_ot) | Catalogue order code or supplier number, footprint and pad count agree. | unmatched |
| U$5, U$6, U$15, U$17 | 4 | [`mechanical_mounting_hole_3_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_3_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| X3 | 1 | [`electronic_connector_micro_usb_surface_mount_5_pin_right_angle_4ucon_20329`](https://oom.lt/electronic_connector_micro_usb_surface_mount_5_pin_right_angle_4ucon_20329) | 4UCONN-20329 contact map consistent, probable geometry. Representative family only. | unmatched |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| A0 | SWITCH_TACT_SMT_6MMSMALL | 6MM_SMT | No supported OOMP component family could be inferred. |
| B0 | SWITCH_TACT_SMT_6MMSMALL | 6MM_SMT | No supported OOMP component family could be inferred. |
| D1 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| D2 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| DOWN0 | SWITCH_TACT_SMT_6MMSMALL | 6MM_SMT | Component family was inferred, but package size was not. |
| FB1 | Ferrite | 0805-NO | The component value could not be normalized into an OOMP ID. |
| I2C0 | JST PH 4 | JSTPH4 | No supported OOMP component family could be inferred. |
| IC1 | 74165TSSOP | TSSOP16 | No supported OOMP component family could be inferred. |
| LCD1 | DISP_LCD_JDT1800 | JD-T1800 | No supported OOMP component family could be inferred. |
| LED1 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| LED2 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| LED3 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| LED4 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| LED5 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| LEFT0 | SWITCH_TACT_SMT_6MMSMALL | 6MM_SMT | No supported OOMP component family could be inferred. |
| MS1 | FEATHERWING_SMTDUALNOHOLES | FEATHERWING_SMT_NOHOLES | No supported OOMP component family could be inferred. |
| NEOPIX0 | JST PH 3 | JSTPH3 | No supported OOMP component family could be inferred. |
| Q1 | DMG3405 | SOT23-R | Component family was inferred, but package size was not. |
| Q2 | DMG3405 | SOT23-R | Component family was inferred, but package size was not. |
| RIGHT0 | SWITCH_TACT_SMT_6MMSMALL | 6MM_SMT | PCB pad count or mounting type conflicts with the inferred part. |
| SELECT0 | SWITCH_TACT_SMT_6MMSMALL | 6MM_SMT | No supported OOMP component family could be inferred. |
| SENSE0 | JST PH 3 | JSTPH3 | No supported OOMP component family could be inferred. |
| SP1 | SPEAKER_7.5MM | BUZZER_SMT_7.5MM | No supported OOMP component family could be inferred. |
| START0 | SWITCH_TACT_SMT_6MMSMALL | 6MM_SMT | No supported OOMP component family could be inferred. |
| SW1 | SPST_TACT-EVQQ2 | EVQ-Q2_SMALLER | open contact |
| U4 | ALS-PT21 | ALS-PT26-21C | Component family was inferred, but package size was not. |
| U$13 | CON_MOLEX_2P | 53398-0271 | No supported OOMP component family could be inferred. |
| U$24 | ATSAMD51J19 | PQFN64-1 | No supported OOMP component family could be inferred. |
| UP0 | SWITCH_TACT_SMT_6MMSMALL | 6MM_SMT | No supported OOMP component family could be inferred. |
| X1 | JSTPH | JSTPH2 | No supported OOMP component family could be inferred. |
| X2 | 2x5 0.05" SWD | 2X05_1.27MM_BOX_POSTS | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **338 DRC violations** (80 errors and 258 warnings) and **120 unconnected items**. 42 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-PyBadge-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_py_badge_pcb_adafruit_py_badge_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [controller](../../navigation/board_pattern/controller/README.md) / [example_0007](../board_pattern_controller/example/example_0007/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit Py Badge modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0570/README.md) · [SPI](../interface_digital_spi/example/example_0252/README.md) · [UART](../interface_digital_uart/example/example_0306/README.md) · [USB data](../interface_digital_usb/example/example_0203/README.md) · [SWD](../interface_programming_swd/example/example_0083/README.md) |
| [Connector standard](../connector_standard/README.md) | [Cortex debug](../connector_standard_programming_cortex_debug/example/example_0039/README.md) |
| [Component role](../component_role/README.md) | [USB receptacle](../component_role_connector_usb_receptacle/example/example_0156/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0508/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0339/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0442/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0204/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0180/README.md) |

**Still to verify** · Confirm light sensor U4. ALS-PT21 value and PT26-21C package disagree.

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Resistor network](#circuit-1) | [Activity](#circuit-2) | [I²C level shift](#circuit-3) | [Microcontroller](#circuit-4) | [Panel](#circuit-5) | [Linear regulator](#circuit-6) | [Motion sensor](#circuit-7) | [Optical sensor](#circuit-8) | [Capacitor](#circuit-9) | [Diode](#circuit-10) | [Rail bias](#circuit-11) | [Resistor](#circuit-12) | [Transistor](#circuit-13) | [Amplifier](#circuit-14) | [Speaker](#circuit-15) | [Charger](#circuit-16) | [Strap](#circuit-17) | [Audio](#circuit-18) | [Power · JST PH](#circuit-19) | [GPIO header](#circuit-20) | [SWD header](#circuit-21) | [I²C · JST PH](#circuit-22) | [Power and data · JST PH](#circuit-23) | [USB](#circuit-24) | [Switch](#circuit-25) | [Addressable LED](#circuit-26) | [Shift register](#circuit-27) | [Flash](#circuit-28) | [VCC rail bypass](#circuit-29) | [+3V3 rail bypass](#circuit-30) | [Ferrite](#circuit-31) | [Reset bias](#circuit-32) | [Test contacts](#circuit-33)

<a name="circuit-1"></a>
### Resistor network · 3 × 100K · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Resistor network · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0165](../functional_block_configuration_resistor_network/example/example_0165/README.md) | [R1 100K](https://oom.lt/electronic_resistor_array_4_x_0603_convex_100000_ohm_8_pin) |
| [B2 · Resistor network · R10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0166](../functional_block_configuration_resistor_network/example/example_0166/README.md) | [R10 100K](https://oom.lt/electronic_resistor_array_4_x_0603_convex_100000_ohm_8_pin) |
| [B3 · Resistor network · R11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0167](../functional_block_configuration_resistor_network/example/example_0167/README.md) | [R11 100K](https://oom.lt/electronic_resistor_array_4_x_0603_convex_100000_ohm_8_pin) |
| [B4 · Resistor network · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0168](../functional_block_configuration_resistor_network/example/example_0168/README.md) | [R4 10K](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) |

<a name="circuit-2"></a>
### Activity · ORANGE · RED

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Activity · CHG0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0199](../functional_block_indicator_activity/example/example_0199/README.md) | [CHG0 ORANGE](https://oom.lt/electronic_led_0805) · [R2 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B6 · Activity · L0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0200](../functional_block_indicator_activity/example/example_0200/README.md) | [L0 RED](https://oom.lt/electronic_led_0805_red) · [R7 2.2K](https://oom.lt/electronic_resistor_0603_2200_ohm) |

<a name="circuit-3"></a>
### I²C level shift · Q4 · BSS138

The MOSFET circuit connects signals that use different logic voltages.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · I²C level shift · Q4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [dual_i2c](../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) / [example_0033](../functional_block_level_translation_mosfet_dual_i2c/example/example_0033/README.md) | [Q4 BSS138](https://oom.lt/electronic_transistor_sot_363_6_mosfet_n_channel_dual) |

<a name="circuit-4"></a>
### Microcontroller · U$24 · ATSAMD51J19

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Microcontroller · U$24](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atsamd51j19](../../navigation/functional_block/controller/microcontroller/atsamd51j19/README.md) / [example_0003](../functional_block_controller_microcontroller_atsamd51j19/example/example_0003/README.md) | U$24 ATSAMD51J19 (unmatched) |

<a name="circuit-5"></a>
### Panel · LCD1 · DISP_LCD_JDT1800

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Panel · LCD1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [example_0027](../functional_block_display_panel/example/example_0027/README.md) | LCD1 DISP_LCD_JDT1800 (unmatched) · [C11 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-6"></a>
### Linear regulator · U2 · AP2112-3.3

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112](../../navigation/functional_block/power_supply/linear_regulator/ap2112/README.md) / [example_0029](../functional_block_power_supply_linear_regulator_ap2112/example/example_0029/README.md)<br>↳ Output bypass · C7 1uF · +3V3 to GND<br>↳ Output bypass · C8 10µF · +3V3 to GND | [U2 AP2112-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) · [C8 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C7 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-7"></a>
### Motion sensor · IC4 · LIS3DH

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Motion sensor · IC4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [motion](../../navigation/functional_block/sensor/motion/README.md) / [lis3dh](../../navigation/functional_block/sensor/motion/lis3dh/README.md) / [example_0008](../functional_block_sensor_motion_lis3dh/example/example_0008/README.md)<br>↳ Local bypass · C14 10uF · +3V3 to GND<br>↳ Local bypass · C2 1uF · +3V3 to GND | [IC4 LIS3DH](https://oom.lt/electronic_sensor_accelerometer_lga_16_st_lis3dhtr) · [C14 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C2 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-8"></a>
### Optical sensor · U4 · ALS-PT21

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Optical sensor · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [optical](../../navigation/functional_block/sensor/optical/README.md) / [phototransistor](../../navigation/functional_block/sensor/optical/phototransistor/README.md) / [example_0004](../functional_block_sensor_optical_phototransistor/example/example_0004/README.md) | U4 ALS-PT21 (unmatched) |

<a name="circuit-9"></a>
### Capacitor · 2 × 0.1uF · 2 × 10uF + 2 more

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Capacitor · C17](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0329](../functional_block_analog_capacitor/example/example_0329/README.md) | [C17 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B14 · Capacitor · C9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0330](../functional_block_analog_capacitor/example/example_0330/README.md) | [C9 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B15 · Capacitor · C15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0331](../functional_block_analog_capacitor/example/example_0331/README.md) | [C15 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B16 · Capacitor · C18](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0332](../functional_block_analog_capacitor/example/example_0332/README.md) | [C18 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B17 · Capacitor · C16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0333](../functional_block_analog_capacitor/example/example_0333/README.md) | [C16 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B18 · Capacitor · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0334](../functional_block_analog_capacitor/example/example_0334/README.md) | [C6 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B19 · Capacitor · C13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0335](../functional_block_analog_capacitor/example/example_0335/README.md) | [C13 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B20 · Capacitor · C19](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0336](../functional_block_analog_capacitor/example/example_0336/README.md) | [C19 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-10"></a>
### Diode · 2 × 3.6V · MBR0540

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Diode · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0178](../functional_block_analog_diode/example/example_0178/README.md) | D1 3.6V (unmatched) |
| [B22 · Diode · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0179](../functional_block_analog_diode/example/example_0179/README.md) | D2 3.6V (unmatched) |
| [B23 · Diode · D4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0180](../functional_block_analog_diode/example/example_0180/README.md) | [D4 MBR0540](https://oom.lt/electronic_diode_schottky_sod_123_onsemi_mbr0540) |

<a name="circuit-11"></a>
### Rail bias · 2 × 100K · 2 × 10K + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Rail bias · R17](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0410](../functional_block_analog_rail_bias/example/example_0410/README.md) | [R17 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B25 · Rail bias · R19](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0411](../functional_block_analog_rail_bias/example/example_0411/README.md) | [R19 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B26 · Rail bias · R15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0412](../functional_block_analog_rail_bias/example/example_0412/README.md) | [R15 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B27 · Rail bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0413](../functional_block_analog_rail_bias/example/example_0413/README.md) | [R3 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B28 · Rail bias · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0414](../functional_block_analog_rail_bias/example/example_0414/README.md) | [R8 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) |

<a name="circuit-12"></a>
### Resistor · 2 × 1K · 10 + 2 more

| Circuit and taxonomy | Components |
|---|---|
| [B29 · Resistor · R16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0210](../functional_block_analog_resistor/example/example_0210/README.md) | [R16 10](https://oom.lt/electronic_resistor_0603_10_ohm) |
| [B30 · Resistor · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0211](../functional_block_analog_resistor/example/example_0211/README.md) | [R5 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B31 · Resistor · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0212](../functional_block_analog_resistor/example/example_0212/README.md) | [R6 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B32 · Resistor · R12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0213](../functional_block_analog_resistor/example/example_0213/README.md) | [R12 47K](https://oom.lt/electronic_resistor_0603_47000_ohm) |
| [B33 · Resistor · R9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0214](../functional_block_analog_resistor/example/example_0214/README.md) | R9 DNP (unmatched) |

<a name="circuit-13"></a>
### Transistor · 2 × DMG3405 · BSS138

| Circuit and taxonomy | Components |
|---|---|
| [B34 · Transistor · Q3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [example_0047](../functional_block_analog_transistor/example/example_0047/README.md) | [Q3 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) |
| [B35 · Transistor · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [example_0048](../functional_block_analog_transistor/example/example_0048/README.md) | Q1 DMG3405 (unmatched) |
| [B36 · Transistor · Q2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [example_0049](../functional_block_analog_transistor/example/example_0049/README.md) | Q2 DMG3405 (unmatched) |

<a name="circuit-14"></a>
### Amplifier · IC2 · PAM8301

| Circuit and taxonomy | Components |
|---|---|
| [B37 · Amplifier · IC2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [amplifier](../../navigation/functional_block/audio/amplifier/README.md) / [example_0023](../functional_block_audio_amplifier/example/example_0023/README.md) | [IC2 PAM8301](https://oom.lt/electronic_ic_audio_mono_class_d_amplifier_sot_23_6_diodes_incorporated_pam8301aaf) |

<a name="circuit-15"></a>
### Speaker · SP1 · SPEAKER_7.5MM

| Circuit and taxonomy | Components |
|---|---|
| [B38 · Speaker · SP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [speaker](../../navigation/functional_block/audio/speaker/README.md) / [example_0005](../functional_block_audio_speaker/example/example_0005/README.md) | SP1 SPEAKER_7.5MM (unmatched) |

<a name="circuit-16"></a>
### Charger · U3 · MCP73831T-2ACI/OT

| Circuit and taxonomy | Components |
|---|---|
| [B39 · Charger · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [example_0016](../functional_block_battery_charger/example/example_0016/README.md)<br>↳ Local bypass · C3 10µF · VBAT to GND (inferred, 1.62 mm) | [U3 MCP73831T-2ACI/OT](https://oom.lt/electronic_ic_power_management_battery_charger_ic_sot_23_5_microchip_mcp73831t_2aci_ot) |
| [B69 · Local bypass for U3 (inferred) · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B69)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0529](../functional_block_power_supply_bypass/example/example_0529/README.md) | [C3 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-17"></a>
### Strap · SOLDERJUMPERCLOSED · SOLDERJUMPER_2WAY

| Circuit and taxonomy | Components |
|---|---|
| [B40 · Strap · SJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0203](../functional_block_configuration_strap/example/example_0203/README.md) | SJ2 SOLDERJUMPERCLOSED (unmatched) |
| [B41 · Strap · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B41)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0204](../functional_block_configuration_strap/example/example_0204/README.md) | SJ1 SOLDERJUMPER_2WAY (unmatched) |

<a name="circuit-18"></a>
### Audio · U$13 · CON_MOLEX_2P

| Circuit and taxonomy | Components |
|---|---|
| [B42 · Audio · U$13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B42)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [audio](../../navigation/functional_block/connector/audio/README.md) / [example_0013](../functional_block_connector_audio/example/example_0013/README.md) | U$13 CON_MOLEX_2P (unmatched) |

<a name="circuit-19"></a>
### Power · JST PH · X1 · 2 pads · 2 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B43 · Power · JST PH · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B43)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0055](../functional_block_connector_contact/example/example_0055/README.md)<br>X1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [jst](../../navigation/functional_block/connector/power/jst/README.md) / [ph](../../navigation/functional_block/connector/power/jst/ph/README.md) / [2_mm](../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | X1 JSTPH (unmatched) |

<a name="circuit-20"></a>
### GPIO header · MS1 · 56 pads

| Circuit and taxonomy | Components |
|---|---|
| [B44 · GPIO header · MS1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B44)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [feather](../../navigation/functional_block/connector/header/feather/README.md) / [example_0013](../functional_block_connector_header_feather/example/example_0013/README.md)<br>MS1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) | MS1 FEATHERWING_SMTDUALNOHOLES (unmatched) |

<a name="circuit-21"></a>
### SWD header · X2 · 2 × 5 · 1.27 mm

| Circuit and taxonomy | Components |
|---|---|
| [B45 · SWD header · X2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B45)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [swd](../../navigation/functional_block/connector/header/swd/README.md) / [example_0005](../functional_block_connector_header_swd/example/example_0005/README.md)<br>X2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [swd](../../navigation/functional_block/connector/swd/README.md) / [header](../../navigation/functional_block/connector/swd/header/README.md) / [1_27_mm](../../navigation/functional_block/connector/swd/header/1_27_mm/README.md) / [dual_row](../../navigation/functional_block/connector/swd/header/1_27_mm/dual_row/README.md) | X2 2x5 0.05" SWD (unmatched) |

<a name="circuit-22"></a>
### I²C · JST PH · I2C0 · 4 pads · 2 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B46 · I²C · JST PH · I2C0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B46)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [example_0006](../functional_block_connector_i2c/example/example_0006/README.md)<br>I2C0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [ph](../../navigation/functional_block/connector/i2c/jst/ph/README.md) / [2_mm](../../navigation/functional_block/connector/i2c/jst/ph/2_mm/README.md) | I2C0 JST PH 4 (unmatched) |

<a name="circuit-23"></a>
### Power and data · JST PH · 2 × 3 pads · 2 mm

| Circuit and taxonomy | Components |
|---|---|
| [B47 · Power and data · JST PH · NEOPIX0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B47)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [example_0038](../functional_block_connector_jst/example/example_0038/README.md)<br>NEOPIX0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [jst](../../navigation/functional_block/connector/power_and_data/jst/README.md) / [ph](../../navigation/functional_block/connector/power_and_data/jst/ph/README.md) / [2_mm](../../navigation/functional_block/connector/power_and_data/jst/ph/2_mm/README.md) | NEOPIX0 JST PH 3 (unmatched) |
| [B48 · Power and data · JST PH · SENSE0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B48)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [example_0039](../functional_block_connector_jst/example/example_0039/README.md)<br>SENSE0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [jst](../../navigation/functional_block/connector/power_and_data/jst/README.md) / [ph](../../navigation/functional_block/connector/power_and_data/jst/ph/README.md) / [2_mm](../../navigation/functional_block/connector/power_and_data/jst/ph/2_mm/README.md) | SENSE0 JST PH 3 (unmatched) |

<a name="circuit-24"></a>
### USB · X3 · microUSB

| Circuit and taxonomy | Components |
|---|---|
| [B49 · USB · X3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B49)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0101](../functional_block_connector_usb/example/example_0101/README.md) | [X3 microUSB](https://oom.lt/electronic_connector_micro_usb_surface_mount_5_pin_right_angle_4ucon_20329) |

<a name="circuit-25"></a>
### Switch · 8 × SWITCH_TACT_SMT_6MMSMALL · SPST_TACT-EVQQ2 + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B50 · Switch · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B50)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0238](../functional_block_input_switch/example/example_0238/README.md) | [SW1 SPST_TACT-EVQQ2](https://oom.lt/electronic_switch_tactile_surface_mount_panasonic_evq_q2k02w) (candidate) |
| [B51 · Switch · SW11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B51)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0239](../functional_block_input_switch/example/example_0239/README.md) | [SW11 SWITCH_SPDT](https://oom.lt/electronic_switch_slide_surface_mount_spdt_alps_alpine_ssss811101) |
| [B52 · Switch · A0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B52)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0240](../functional_block_input_switch/example/example_0240/README.md) | A0 SWITCH_TACT_SMT_6MMSMALL (unmatched) |
| [B53 · Switch · B0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B53)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0241](../functional_block_input_switch/example/example_0241/README.md) | B0 SWITCH_TACT_SMT_6MMSMALL (unmatched) |
| [B54 · Switch · DOWN0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B54)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0242](../functional_block_input_switch/example/example_0242/README.md) | DOWN0 SWITCH_TACT_SMT_6MMSMALL (unmatched) |
| [B55 · Switch · LEFT0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B55)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0243](../functional_block_input_switch/example/example_0243/README.md) | LEFT0 SWITCH_TACT_SMT_6MMSMALL (unmatched) |
| [B56 · Switch · RIGHT0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B56)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0244](../functional_block_input_switch/example/example_0244/README.md) | RIGHT0 SWITCH_TACT_SMT_6MMSMALL (unmatched) |
| [B57 · Switch · SELECT0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B57)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0245](../functional_block_input_switch/example/example_0245/README.md) | SELECT0 SWITCH_TACT_SMT_6MMSMALL (unmatched) |
| [B58 · Switch · START0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B58)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0246](../functional_block_input_switch/example/example_0246/README.md) | START0 SWITCH_TACT_SMT_6MMSMALL (unmatched) |
| [B59 · Switch · UP0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B59)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0247](../functional_block_input_switch/example/example_0247/README.md) | UP0 SWITCH_TACT_SMT_6MMSMALL (unmatched) |

<a name="circuit-26"></a>
### Addressable LED · 5 × WS2812B3535

| Circuit and taxonomy | Components |
|---|---|
| [B60 · Addressable LED · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B60)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [addressable_led](../../navigation/functional_block/lighting/addressable_led/README.md) / [ws2812](../../navigation/functional_block/lighting/addressable_led/ws2812/README.md) / [example_0063](../functional_block_lighting_addressable_led_ws2812/example/example_0063/README.md) | LED1 WS2812B3535 (unmatched) |
| [B61 · Addressable LED · LED2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B61)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [addressable_led](../../navigation/functional_block/lighting/addressable_led/README.md) / [ws2812](../../navigation/functional_block/lighting/addressable_led/ws2812/README.md) / [example_0064](../functional_block_lighting_addressable_led_ws2812/example/example_0064/README.md) | LED2 WS2812B3535 (unmatched) |
| [B62 · Addressable LED · LED3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B62)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [addressable_led](../../navigation/functional_block/lighting/addressable_led/README.md) / [ws2812](../../navigation/functional_block/lighting/addressable_led/ws2812/README.md) / [example_0065](../functional_block_lighting_addressable_led_ws2812/example/example_0065/README.md) | LED3 WS2812B3535 (unmatched) |
| [B63 · Addressable LED · LED4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B63)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [addressable_led](../../navigation/functional_block/lighting/addressable_led/README.md) / [ws2812](../../navigation/functional_block/lighting/addressable_led/ws2812/README.md) / [example_0066](../functional_block_lighting_addressable_led_ws2812/example/example_0066/README.md) | LED4 WS2812B3535 (unmatched) |
| [B64 · Addressable LED · LED5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B64)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [addressable_led](../../navigation/functional_block/lighting/addressable_led/README.md) / [ws2812](../../navigation/functional_block/lighting/addressable_led/ws2812/README.md) / [example_0067](../functional_block_lighting_addressable_led_ws2812/example/example_0067/README.md) | LED5 WS2812B3535 (unmatched) |

<a name="circuit-27"></a>
### Shift register · IC1 · 74165TSSOP

| Circuit and taxonomy | Components |
|---|---|
| [B65 · Shift register · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B65)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [shift_register](../../navigation/functional_block/logic/shift_register/README.md) / [example_0002](../functional_block_logic_shift_register/example/example_0002/README.md)<br>↳ Local bypass · C1 1uF · +3V3 to GND (inferred, 2.03 mm) | IC1 74165TSSOP (unmatched) |
| [B70 · Local bypass for IC1 (inferred) · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B70)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0530](../functional_block_power_supply_bypass/example/example_0530/README.md) | [C1 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-28"></a>
### Flash · U1 · GD25Q16

| Circuit and taxonomy | Components |
|---|---|
| [B66 · Flash · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B66)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [flash](../../navigation/functional_block/memory/flash/README.md) / [example_0023](../functional_block_memory_flash/example/example_0023/README.md) | [U1 GD25Q16](https://oom.lt/electronic_ic_memory_serial_nor_flash_16_megabit_soic_8_208_mil_gigadevice_gd25q16csigr) |

<a name="circuit-29"></a>
### VCC rail bypass · C10 · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B67 · VCC rail bypass · C10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B67)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0527](../functional_block_power_supply_bypass/example/example_0527/README.md) | [C10 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-30"></a>
### +3V3 rail bypass · 2 × 1uF · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B68 · +3V3 rail bypass · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B68)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0528](../functional_block_power_supply_bypass/example/example_0528/README.md) | [C5 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B71 · +3V3 rail bypass · C12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B71)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0531](../functional_block_power_supply_bypass/example/example_0531/README.md) | [C12 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B72 · +3V3 rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B72)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0532](../functional_block_power_supply_bypass/example/example_0532/README.md) | [C4 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-31"></a>
### Ferrite · FB1 · Ferrite

| Circuit and taxonomy | Components |
|---|---|
| [B73 · Ferrite · FB1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B73)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [ferrite](../../navigation/functional_block/power_supply/ferrite/README.md) / [example_0074](../functional_block_power_supply_ferrite/example/example_0074/README.md) | FB1 Ferrite (unmatched) |

<a name="circuit-32"></a>
### Reset bias · R14 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B74 · Reset bias · R14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B74)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0040](../functional_block_programming_reset_bias/example/example_0040/README.md) | [R14 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-33"></a>
### Test contacts · 3 × TESTPOINTROUND2MM

| Circuit and taxonomy | Components |
|---|---|
| [B75 · Test contacts · TP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B75)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0255](../functional_block_test_contact/example/example_0255/README.md) | TP6 TESTPOINTROUND2MM (unmatched) |
| [B76 · Test contacts · TP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B76)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0256](../functional_block_test_contact/example/example_0256/README.md) | TP7 TESTPOINTROUND2MM (unmatched) |
| [B77 · Test contacts · TP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8dc4e5&block=B77)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0257](../functional_block_test_contact/example/example_0257/README.md) | TP8 TESTPOINTROUND2MM (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U4 value ALS-PT21 differs from PT26-21C footprint. IC1 captures BUTTON0 through BUTTON7. Verify the R10 and R11 button pairs against original CAD. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

77 blocks · 422 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm light sensor U4. ALS-PT21 value and PT26-21C package disagree.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [MS1](oomp_normalized/presentation/functional_blocks.html#B44) | Feather host | SDA and SCL reach the accelerometer. MISO, MOSI, SCK, TX and RX reach the SAMD. Check shared pins. |
| [X2](oomp_normalized/presentation/functional_blocks.html#B45) | SWD debug | SWDIO and SWCLK reach the controller. Check reset and target supply before attaching a probe. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED1](oomp_normalized/presentation/functional_blocks.html#B60) → [LED2](oomp_normalized/presentation/functional_blocks.html#B61) → [LED3](oomp_normalized/presentation/functional_blocks.html#B62) → [LED4](oomp_normalized/presentation/functional_blocks.html#B63) → [LED5](oomp_normalized/presentation/functional_blocks.html#B64)

Input side · R9.1 (DNP, other side LED2.3, LED3.1), U$24.32

Output side · no further contact on this net
<!-- catalogue-blocks:end -->
