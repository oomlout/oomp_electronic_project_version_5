# Hardware/MicroMod_ATP_Constellation

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sparkfun_micro_mod_atp_carrier_board_promo_constellation_micro_mod_atp_constellation_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **36 of 56 eligible references (64.3%)**. Those matches cover 17 distinct catalogue entries. The matcher excluded 211 other references. The PCB contains 221 footprints. The last render placed 27 component models. Check model coverage for BT1, U5, J6, D6, D4, J25, J24, D1, H5, J1, F2, J21, D7, J10, S1, J8, C2, S2, J2, J12, J17, J14, J4. The match total includes 6 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| BT1 | 1 | [`electronic_battery_coin_cell_6_8_mm_maxell_ml414h`](https://oom.lt/electronic_battery_coin_cell_6_8_mm_maxell_ml414h) | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| C1, C6 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2 | 1 | [`electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj`](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |
| C5 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C7, C13 | 2 | [`electronic_capacitor_0603_220_nano_farad`](https://oom.lt/electronic_capacitor_0603_220_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D2, D3 | 2 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D6 | 1 | [`electronic_diode_schottky_sod_323_infineon_bat60a`](https://oom.lt/electronic_diode_schottky_sod_323_infineon_bat60a) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| H1, H2, H3, H4, H6, H7 | 6 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| J3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J9, J11, J16, J22 | 4 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J13, J15, J18, J23, J26 | 5 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J19, J20 | 2 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Right-angle Qwiic footprint matches four JST SH contacts and both mounting tabs. | placed |
| R1, R4, R8 | 3 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R3 | 2 | [`electronic_resistor_0603_5100_ohm`](https://oom.lt/electronic_resistor_0603_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5 | 1 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R9 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R10 | 1 | [`electronic_resistor_0603_20000_ohm`](https://oom.lt/electronic_resistor_0603_20000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | 3.3V | SOD-323 | Component family was inferred, but package size was not. |
| D4 | 1A/15V/220mV | DO-214BA | Component family was inferred, but package size was not. |
| D7 | 1A/23V/620mV | SOD-323 | Component family was inferred, but package size was not. |
| F2 | 6V/2A | 1210 | No supported OOMP component family could be inferred. |
| H5 | STAND-OFF-REFLOW2.5MM_TALL | STAND-OFF-REFLOW-M2.5 | No supported OOMP component family could be inferred. |
| J1 | USB_C_2-LAYER_PADS | USB-C-16P-2LAYER-PADS | Component family was inferred, but package size was not. |
| J2 | JTAG | 2X5-PTH-1.27MM | No supported OOMP component family could be inferred. |
| J4 | USB_A_SMT_FEMALE | USB-A-S-SILK-FEMALE | No supported OOMP component family could be inferred. |
| J6 | MICROMOD-2222-C | M.2-CONNECTOR-E | No supported OOMP component family could be inferred. |
| J8 | 1X04_SMD_STRAIGHT_COMBO | 1X04_SMD_VERTICAL_COMBO | PCB pad count or mounting type conflicts with the inferred part. |
| J10 | CONN_05VERT_FEMALE_HEADER | 1X05_SMD_VERTICAL_COMBO | PCB pad count or mounting type conflicts with the inferred part. |
| J12 | CONN_12SMD_COMBINED | 1X12_SMD_COMBINED | PCB pad count or mounting type conflicts with the inferred part. |
| J14 | CONN_08SMD-COMBO-FEMALE | 1X08_SMD_COMBINED | PCB pad count or mounting type conflicts with the inferred part. |
| J17 | CONN_08SMD-COMBO-FEMALE | 1X08_SMD_COMBINED | PCB pad count or mounting type conflicts with the inferred part. |
| J21 | 1X04_SMD_STRAIGHT_COMBO | 1X04_SMD_VERTICAL_COMBO | PCB pad count or mounting type conflicts with the inferred part. |
| J24 | CONN_08SMD-COMBO-FEMALE | 1X08_SMD_COMBINED | PCB pad count or mounting type conflicts with the inferred part. |
| J25 | CONN_08SMD-COMBO-FEMALE | 1X08_SMD_COMBINED | PCB pad count or mounting type conflicts with the inferred part. |
| S1 | Reset | TACTILE_SWITCH_SMD_5.2MM | No supported OOMP component family could be inferred. |
| S2 | BOOT | TACTILE_SWITCH_SMD_5.2MM | No supported OOMP component family could be inferred. |
| U5 | AP7361C-33 | UDFN-8 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/MicroMod_ATP_Carrier_Board_Promo_Constellation)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=847aee) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_micro_mod_atp_carrier_board_promo_constellation_micro_mod_atp_constellation_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [adapter](../../navigation/board_pattern/adapter/README.md) / [carrier](../../navigation/board_pattern/adapter/carrier/README.md) / [example_0010](../board_pattern_adapter_carrier/example/example_0010/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Micro Mod ATP Constellation modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0532/README.md) · [SPI](../interface_digital_spi/example/example_0234/README.md) · [UART](../interface_digital_uart/example/example_0281/README.md) · [SWD](../interface_programming_swd/example/example_0075/README.md) |
| [Form factor](../form_factor/README.md) | [MicroMod carrier](../form_factor_micromod_carrier/example/example_0009/README.md) |
| [Connector standard](../connector_standard/README.md) | [Qwiic](../connector_standard_i2c_qwiic/example/example_0127/README.md) · [Cortex debug](../connector_standard_programming_cortex_debug/example/example_0034/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0426/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0475/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0301/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0413/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0168/README.md) |

[USB configuration](#circuit-1) | [I²C · JST](#circuit-2) | [Indicator](#circuit-3) | [Linear regulator](#circuit-4) | [Diode](#circuit-5) | [Rail bias](#circuit-6) | [Resistor](#circuit-7) | [Backup](#circuit-8) | [Strap](#circuit-9) | [Electrical standoff](#circuit-10) | [Power and data header](#circuit-11) | [USB header](#circuit-12) | [SPI header](#circuit-13) | [GPIO header](#circuit-14) | [I²S header](#circuit-15) | [I²C header](#circuit-16) | [SWD header](#circuit-17) | [Micromod](#circuit-18) | [Switch](#circuit-19) | [3.3V rail bypass](#circuit-20) | [Reset](#circuit-21) | [Overcurrent](#circuit-22) | [Test contacts](#circuit-23)

<a name="circuit-1"></a>
### USB configuration · USB_C_2-LAYER_PADS · USB_A_SMT_FEMALE

| Circuit and taxonomy | Components |
|---|---|
| [B1 · USB configuration · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=847aee&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0328](../functional_block_connector_usb/example/example_0328/README.md) | J1 USB_C_2-LAYER_PADS (unmatched) · [R2 5.1k](https://oom.lt/electronic_resistor_0603_5100_ohm) · [R3 5.1k](https://oom.lt/electronic_resistor_0603_5100_ohm) |
| [B40 · USB · J4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=847aee&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0329](../functional_block_connector_usb/example/example_0329/README.md) | J4 USB_A_SMT_FEMALE (unmatched) |

<a name="circuit-2"></a>
### I²C · JST · 2 × 4 pads · 1 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · I²C · JST · J19](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=847aee&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [example_0069](../functional_block_connector_i2c_qwiic/example/example_0069/README.md)<br>J19 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | [J19 QWIIC_RIGHT_ANGLE](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) |
| [B3 · I²C · JST · J20](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=847aee&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [example_0080](../functional_block_connector_i2c_qwiic/example/example_0080/README.md)<br>J20 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | [J20 QWIIC_RIGHT_ANGLE](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) |

<a name="circuit-3"></a>
### Indicator · 2 × RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Indicator · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=847aee&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0306](../functional_block_indicator_status_power/example/example_0306/README.md) | [D2 RED](https://oom.lt/electronic_led_0603_red) · [R1 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · UNK3V3_LED0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |
| [B5 · Indicator · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=847aee&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0307](../functional_block_indicator_status_power/example/example_0307/README.md) | [D3 RED](https://oom.lt/electronic_led_0603_red) · [R4 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · VIN_LED0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |

<a name="circuit-4"></a>
### Linear regulator · U5 · AP7361C-33

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Linear regulator · U5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=847aee&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [example_0102](../functional_block_power_supply_linear_regulator/example/example_0102/README.md)<br>↳ Input bypass · C1 0.1uF · VIN to GND<br>↳ Input bypass · C13 0.22uF · VIN to GND<br>↳ Input bypass · C2 10uF · VIN to GND | U5 AP7361C-33 (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C13 0.22uF](https://oom.lt/electronic_capacitor_0603_220_nano_farad) · [C2 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj) |

<a name="circuit-5"></a>
### Diode · 1A/15V/220mV · 1A/23V/620mV + 2 more

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Diode · D4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=847aee&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0522](../functional_block_analog_diode/example/example_0522/README.md) | D4 1A/15V/220mV (unmatched) |
| [B8 · Diode · D7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=847aee&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0415](../functional_block_analog_diode/example/example_0415/README.md) | D7 1A/23V/620mV (unmatched) |
| [B9 · Diode · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=847aee&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0524](../functional_block_analog_diode/example/example_0524/README.md) | D1 3.3V (unmatched) |
| [B10 · Diode · D6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=847aee&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0523](../functional_block_analog_diode/example/example_0523/README.md) | [D6 3A/10V/280mV](https://oom.lt/electronic_diode_schottky_sod_323_infineon_bat60a) |

<a name="circuit-6"></a>
### Rail bias · 100k · 10k + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Rail bias · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=847aee&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1744](../functional_block_analog_rail_bias/example/example_1744/README.md) | [R5 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B12 · Rail bias · R9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=847aee&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1856](../functional_block_analog_rail_bias/example/example_1856/README.md) | [R9 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B13 · Rail bias · R10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=847aee&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1055](../functional_block_analog_rail_bias/example/example_1055/README.md) | [R10 20k](https://oom.lt/electronic_resistor_0603_20000_ohm) |

<a name="circuit-7"></a>
### Resistor · R8 · 1k

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Resistor · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=847aee&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1072](../functional_block_analog_resistor/example/example_1072/README.md) | [R8 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-8"></a>
### Backup · BT1 · ML414H

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Backup · BT1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=847aee&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [backup](../../navigation/functional_block/battery/backup/README.md) / [example_0019](../functional_block_battery_backup/example/example_0019/README.md) | [BT1 ML414H](https://oom.lt/electronic_battery_coin_cell_6_8_mm_maxell_ml414h) |

<a name="circuit-9"></a>
### Strap · 2 × JUMPER-SMT_2_NO_SILK · JUMPER-COMBO_2_NC_TRACE

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Strap · MEAS0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=847aee&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0883](../functional_block_configuration_strap/example/example_0883/README.md) | MEAS0 JUMPER-COMBO_2_NC_TRACE (unmatched) |
| [B17 · Strap · BYP0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=847aee&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0556](../functional_block_configuration_strap/example/example_0556/README.md) | BYP0 JUMPER-SMT_2_NO_SILK (unmatched) |
| [B18 · Strap · EN0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=847aee&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0884](../functional_block_configuration_strap/example/example_0884/README.md) | EN0 JUMPER-SMT_2_NO_SILK (unmatched) |

<a name="circuit-10"></a>
### Electrical standoff · H5 · STAND-OFF-REFLOW2.5MM_TALL

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Electrical standoff · H5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=847aee&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [electrical_standoff](../../navigation/functional_block/connector/electrical_standoff/README.md) / [example_0016](../functional_block_connector_electrical_standoff/example/example_0016/README.md) | H5 STAND-OFF-REFLOW2.5MM_TALL (unmatched) |

<a name="circuit-11"></a>
### Power and data header · 3 × 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Power and data header · J8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=847aee&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2526](../functional_block_connector_header/example/example_2526/README.md)<br>J8 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | J8 1X04_SMD_STRAIGHT_COMBO (unmatched) |
| [B21 · Power and data header · J9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=847aee&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2527](../functional_block_connector_header/example/example_2527/README.md)<br>J9 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [J9 CONN_041X04_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B23 · Power and data header · J22](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=847aee&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2529](../functional_block_connector_header/example/example_2529/README.md)<br>J22 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [J22 CONN_041X04_NO_SILK_NO_POP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-12"></a>
### USB header · J11 · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B22 · USB header · J11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=847aee&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2528](../functional_block_connector_header/example/example_2528/README.md)<br>J11 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [header](../../navigation/functional_block/connector/usb/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/usb/header/2_54_mm/README.md) | [J11 CONN_041X04_NO_SILK_NO_POP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-13"></a>
### SPI header · 8 pads · 2.54 mm · 12 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B24 · SPI header · J13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=847aee&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2530](../functional_block_connector_header/example/example_2530/README.md)<br>J13 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | [J13 CONN_08NO_SILK_DNP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B37 · SPI header · J12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=847aee&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [io](../../navigation/functional_block/connector/header/io/README.md) / [example_0032](../functional_block_connector_header_io/example/example_0032/README.md)<br>J12 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | J12 CONN_12SMD_COMBINED (unmatched) |

<a name="circuit-14"></a>
### GPIO header · 6 × 8 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B25 · GPIO header · J15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=847aee&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2531](../functional_block_connector_header/example/example_2531/README.md)<br>J15 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [J15 CONN_08NO_SILK_FEMALE_PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B26 · GPIO header · J18](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=847aee&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2532](../functional_block_connector_header/example/example_2532/README.md)<br>J18 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [J18 CONN_08NO_SILK_FEMALE_PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B28 · GPIO header · J26](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=847aee&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2534](../functional_block_connector_header/example/example_2534/README.md)<br>J26 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [J26 CONN_08NO_SILK_FEMALE_PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B29 · GPIO header · J14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=847aee&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2535](../functional_block_connector_header/example/example_2535/README.md)<br>J14 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | J14 CONN_08SMD-COMBO-FEMALE (unmatched) |
| [B30 · GPIO header · J17](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=847aee&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2536](../functional_block_connector_header/example/example_2536/README.md)<br>J17 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | J17 CONN_08SMD-COMBO-FEMALE (unmatched) |
| [B32 · GPIO header · J25](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=847aee&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2538](../functional_block_connector_header/example/example_2538/README.md)<br>J25 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | J25 CONN_08SMD-COMBO-FEMALE (unmatched) |

<a name="circuit-15"></a>
### I²S header · 2 × 8 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B27 · I²S header · J23](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=847aee&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2533](../functional_block_connector_header/example/example_2533/README.md)<br>J23 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2s](../../navigation/functional_block/connector/i2s/README.md) / [header](../../navigation/functional_block/connector/i2s/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2s/header/2_54_mm/README.md) | [J23 CONN_08NO_SILK_FEMALE_PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B31 · I²S header · J24](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=847aee&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2537](../functional_block_connector_header/example/example_2537/README.md)<br>J24 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2s](../../navigation/functional_block/connector/i2s/README.md) / [header](../../navigation/functional_block/connector/i2s/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2s/header/2_54_mm/README.md) | J24 CONN_08SMD-COMBO-FEMALE (unmatched) |

<a name="circuit-16"></a>
### I²C header · 2 × 4 pads · 2.54 mm · 2 × 5 pads · 2.54 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B33 · I²C header · J21](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=847aee&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [io](../../navigation/functional_block/connector/header/io/README.md) / [example_0028](../functional_block_connector_header_io/example/example_0028/README.md)<br>J21 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | J21 1X04_SMD_STRAIGHT_COMBO (unmatched) |
| [B34 · I²C header · J16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=847aee&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [io](../../navigation/functional_block/connector/header/io/README.md) / [example_0029](../functional_block_connector_header_io/example/example_0029/README.md)<br>J16 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [J16 CONN_041X04_NO_SILK_NO_POP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B35 · I²C header · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=847aee&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [io](../../navigation/functional_block/connector/header/io/README.md) / [example_0030](../functional_block_connector_header_io/example/example_0030/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [J3 CONN_05NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |
| [B36 · I²C header · J10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=847aee&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [io](../../navigation/functional_block/connector/header/io/README.md) / [example_0031](../functional_block_connector_header_io/example/example_0031/README.md)<br>J10 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | J10 CONN_05VERT_FEMALE_HEADER (unmatched) |

<a name="circuit-17"></a>
### SWD header · J2 · 2 × 5 · 1.27 mm

| Circuit and taxonomy | Components |
|---|---|
| [B38 · SWD header · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=847aee&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [swd](../../navigation/functional_block/connector/header/swd/README.md) / [example_0034](../functional_block_connector_header_swd/example/example_0034/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [swd](../../navigation/functional_block/connector/swd/README.md) / [header](../../navigation/functional_block/connector/swd/header/README.md) / [1_27_mm](../../navigation/functional_block/connector/swd/header/1_27_mm/README.md) / [dual_row](../../navigation/functional_block/connector/swd/header/1_27_mm/dual_row/README.md) | J2 JTAG (unmatched) |

<a name="circuit-18"></a>
### Micromod · J6 · MICROMOD-2222-C

| Circuit and taxonomy | Components |
|---|---|
| [B39 · Micromod · J6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=847aee&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [socket](../../navigation/functional_block/connector/socket/README.md) / [micromod](../../navigation/functional_block/connector/socket/micromod/README.md) / [example_0008](../functional_block_connector_socket_micromod/example/example_0008/README.md) | J6 MICROMOD-2222-C (unmatched) |

<a name="circuit-19"></a>
### Switch · S2 · BOOT

| Circuit and taxonomy | Components |
|---|---|
| [B41 · Switch · S2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=847aee&block=B41)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0455](../functional_block_input_switch/example/example_0455/README.md) | S2 BOOT (unmatched) |

<a name="circuit-20"></a>
### 3.3V rail bypass · 0.1uF · 0.22uF + 1 more

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B42 · 3.3V rail bypass · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=847aee&block=B42)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1051](../functional_block_power_supply_bypass/example/example_1051/README.md) | [C6 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B43 · 3.3V rail bypass · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=847aee&block=B43)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1330](../functional_block_power_supply_bypass/example/example_1330/README.md) | [C7 0.22uF](https://oom.lt/electronic_capacitor_0603_220_nano_farad) |
| [B44 · 3.3V rail bypass · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=847aee&block=B44)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1190](../functional_block_power_supply_bypass/example/example_1190/README.md) | [C5 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-21"></a>
### Reset · S1 · Reset

| Circuit and taxonomy | Components |
|---|---|
| [B45 · Reset · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=847aee&block=B45)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0189](../functional_block_programming_reset/example/example_0189/README.md) | S1 Reset (unmatched) |

<a name="circuit-22"></a>
### Overcurrent · F2 · 6V/2A

| Circuit and taxonomy | Components |
|---|---|
| [B46 · Overcurrent · F2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=847aee&block=B46)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [example_0023](../functional_block_protection_overcurrent/example/example_0023/README.md) | F2 6V/2A (unmatched) |

<a name="circuit-23"></a>
### Test contacts · 3 × TEST-POINT3X5

| Circuit and taxonomy | Components |
|---|---|
| [B47 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=847aee&block=B47)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0965](../functional_block_test_contact/example/example_0965/README.md) | TP1 TEST-POINT3X5 (unmatched) |
| [B48 · Test contacts · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=847aee&block=B48)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0771](../functional_block_test_contact/example/example_0771/README.md) | TP2 TEST-POINT3X5 (unmatched) |
| [B49 · Test contacts · TP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=847aee&block=B49)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0766](../functional_block_test_contact/example/example_0766/README.md) | TP3 TEST-POINT3X5 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

SMD and through rows repeat processor contacts. J11 takes USB host. CAN_RXI/TXO are logic signals. Confirm external drivers. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

49 blocks · 294 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J8](oomp_normalized/presentation/functional_blocks.html#B20) | Supply and reset | VIN, 3.3V, reset and GND are duplicated on both rows. |
| [J9](oomp_normalized/presentation/functional_blocks.html#B21) | Supply and reset | VIN, 3.3V, reset and GND are duplicated on both rows. |
| [J11](oomp_normalized/presentation/functional_blocks.html#B22) | USB host | USBHOST_N and USBHOST_P reach the processor. Check D4 and host power. |
| [J22](oomp_normalized/presentation/functional_blocks.html#B23) | SPI control | SCK and CS only. Data contacts are on J12 and J13. |
| [J13](oomp_normalized/presentation/functional_blocks.html#B24) | SPI and SD | SPI1 shares DAT0 to DAT3. CIPO and COPI need primary SCK and CS from J22. |
| [J15](oomp_normalized/presentation/functional_blocks.html#B25) | Analog and I/O | A0 and A1 accompany G0, G1, PWM0, PWM1 and G9/G10 differential ADC labels. |
| [J18](oomp_normalized/presentation/functional_blocks.html#B26) | GPIO access | G2 through G8 and G11 reach the processor socket. |
| [J23](oomp_normalized/presentation/functional_blocks.html#B27) | Audio and TX | I2S_CLK, SDI, SDO and WS join MCLK. TX1, RTS1 and CTS1 lack RX1 on this row. |
| [J26](oomp_normalized/presentation/functional_blocks.html#B28) | CAN logic and RX | CAN_RXI and CAN_TXO require a transceiver. RX1 and RX2 are receive lines only. D0 and D1 are separate. |
| [J14](oomp_normalized/presentation/functional_blocks.html#B29) | Analog and I/O | A0 and A1 accompany G0, G1, PWM0, PWM1 and G9/G10 differential ADC labels. |
| [J17](oomp_normalized/presentation/functional_blocks.html#B30) | GPIO access | G2 through G8 and G11 reach the processor socket. |
| [J24](oomp_normalized/presentation/functional_blocks.html#B31) | Audio and TX | I2S_CLK, SDI, SDO and WS join MCLK. TX1, RTS1 and CTS1 lack RX1 on this row. |
| [J25](oomp_normalized/presentation/functional_blocks.html#B32) | CAN logic and RX | CAN_RXI and CAN_TXO require a transceiver. RX1 and RX2 are receive lines only. D0 and D1 are separate. |
| [J21](oomp_normalized/presentation/functional_blocks.html#B33) | Secondary I2C | SCL1 and SDA1 share both rows with 3.3V and GND. |
| [J16](oomp_normalized/presentation/functional_blocks.html#B34) | Secondary I2C | SCL1 and SDA1 share both rows with 3.3V and GND. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B35) | Primary I2C | SCL and SDA accompany I2C_INT, 3.3V and GND. The rows parallel one another. |
| [J10](oomp_normalized/presentation/functional_blocks.html#B36) | Primary I2C | SCL and SDA accompany I2C_INT, 3.3V and GND. The rows parallel one another. |
| [J12](oomp_normalized/presentation/functional_blocks.html#B37) | SPI and SD | Both SPI groups reach this row. DAT0 through DAT3 share contacts. Check processor mode. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B38) | SWD debug | SWDCK and SWDIO reach the MicroMod processor with reset, 3.3V and ground. |
<!-- catalogue-blocks:end -->
