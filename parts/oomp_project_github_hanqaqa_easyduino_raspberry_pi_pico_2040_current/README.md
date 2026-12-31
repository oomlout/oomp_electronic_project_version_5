# Raspberry Pi Pico 2040/Easyduino_RP2040

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_hanqaqa_easyduino_raspberry_pi_pico_2040_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_hanqaqa_easyduino_raspberry_pi_pico_2040_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **48 of 48 eligible references (100.0%)**. Those matches cover 18 distinct catalogue entries. The matcher excluded 67 other references. The PCB contains 65 footprints. The last render placed 39 component models. Check model coverage for J1, U3, SW1, SW2, U1. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C5, C6, C7, C8, C9, C10, C11, C12, C15 | 11 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3, C4, C13, C14 | 4 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C16, C17 | 2 | [`electronic_capacitor_0402_27_pico_farad`](https://oom.lt/electronic_capacitor_0402_27_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | [`electronic_diode_schottky_sod_123_ss14`](https://oom.lt/electronic_diode_schottky_sod_123_ss14) | Generic value, symbol and footprint agree with the populated matching rule; no manufacturer or MPN was supplied. | placed |
| D2, D3, D4 | 3 | [`electronic_led_0402_blue`](https://oom.lt/electronic_led_0402_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| H1, H2, H3, H4 | 4 | [`mechanical_mounting_hole_2_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_2_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| J1 | 1 | [`electronic_connector_usb_c_surface_mount_16_pin_shou_han_type_c_16pin_2md_073`](https://oom.lt/electronic_connector_usb_c_surface_mount_16_pin_shou_han_type_c_16pin_2md_073) | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| J3, J4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_20_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J6 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_vertical_3_pin_jst_bm03b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_vertical_3_pin_jst_bm03b_srss_tb) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2, R3, R6, R7 | 5 | [`electronic_resistor_0402_5100_ohm`](https://oom.lt/electronic_resistor_0402_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4, R5 | 2 | [`electronic_resistor_0402_27_ohm`](https://oom.lt/electronic_resistor_0402_27_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R9, R12, R13, R14, R15 | 5 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| SW1, SW2 | 2 | [`electronic_switch_tactile_surface_mount_xunpu_ts_1088_ar02016`](https://oom.lt/electronic_switch_tactile_surface_mount_xunpu_ts_1088_ar02016) | Generic value, symbol and footprint agree with the populated matching rule; no manufacturer or MPN was supplied. | placement_review |
| U1 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_torex_xc6206p332mr`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_torex_xc6206p332mr) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| U2 | 1 | [`electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040`](https://oom.lt/electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U3 | 1 | [`electronic_ic_memory_spi_nor_flash_uson_8_winbond_w25q16jvuxiq`](https://oom.lt/electronic_ic_memory_spi_nor_flash_uson_8_winbond_w25q16jvuxiq) | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| Y1 | 1 | [`electronic_crystal_3225_surface_mount_4_pin_12_mhz_20_pf`](https://oom.lt/electronic_crystal_3225_surface_mount_4_pin_12_mhz_20_pf) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

Every eligible reference has an accepted OOMP match.

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **6 DRC violations** (4 errors and 2 warnings) and **0 unconnected items**. 0 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/Hanqaqa/Easyduino)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=231741) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_hanqaqa_easyduino_raspberry_pi_pico_2040_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu](../../navigation/board_pattern/mcu/README.md) / [rp2040](../../navigation/board_pattern/mcu/rp2040/README.md) / [example_0006](../board_pattern_mcu_rp2040/example/example_0006/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Raspberry Pi Pico 2040 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [USB data](../interface_digital_usb/example/example_0053/README.md) |
| [Component role](../component_role/README.md) | [USB-C CC termination resistor](../component_role_connector_usb_cc_termination_resistor/example/example_0018/README.md) · [USB receptacle](../component_role_connector_usb_receptacle/example/example_0043/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0110/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0130/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0131/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0113/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[USB configuration](#circuit-1) | [Crystal](#circuit-2) | [Indicator](#circuit-3) | [Activity](#circuit-4) | [Microcontroller](#circuit-5) | [Linear regulator](#circuit-6) | [Diode](#circuit-7) | [Rail bias](#circuit-8) | [Resistor](#circuit-9) | [GPIO header](#circuit-10) | [SWD header](#circuit-11) | [Data only · JST SH](#circuit-12) | [Switch](#circuit-13) | [Flash](#circuit-14) | [+3.3V rail bypass](#circuit-15) | [Test contacts](#circuit-16)

<a name="circuit-1"></a>
### USB configuration · J1 · USB_C_Receptacle_USB2.0

| Circuit and taxonomy | Components |
|---|---|
| [B1 · USB configuration · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=231741&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0176](../functional_block_connector_usb/example/example_0176/README.md) | [J1 USB_C_Receptacle_USB2.0](https://oom.lt/electronic_connector_usb_c_surface_mount_16_pin_shou_han_type_c_16pin_2md_073) · [R1 5.1k](https://oom.lt/electronic_resistor_0402_5100_ohm) · [R2 5.1k](https://oom.lt/electronic_resistor_0402_5100_ohm) |

<a name="circuit-2"></a>
### Crystal · Y1 · 12MHz

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Crystal · Y1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=231741&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0074](../functional_block_clock_crystal/example/example_0074/README.md) | [Y1 12MHz](https://oom.lt/electronic_crystal_3225_surface_mount_4_pin_12_mhz_20_pf) · [C16 27p](https://oom.lt/electronic_capacitor_0402_27_pico_farad) · [C17 27p](https://oom.lt/electronic_capacitor_0402_27_pico_farad) |

<a name="circuit-3"></a>
### Indicator · D2 · LED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=231741&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0142](../functional_block_indicator_status_power/example/example_0142/README.md) | [D2 LED](https://oom.lt/electronic_led_0402_blue) · [R12 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) |

<a name="circuit-4"></a>
### Activity · 2 × LED

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Activity · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=231741&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0347](../functional_block_indicator_activity/example/example_0347/README.md) | [D3 LED](https://oom.lt/electronic_led_0402_blue) · [R13 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) |
| [B5 · Activity · D4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=231741&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0348](../functional_block_indicator_activity/example/example_0348/README.md) | [D4 LED](https://oom.lt/electronic_led_0402_blue) · [R14 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) |

<a name="circuit-5"></a>
### Microcontroller · U2 · RP2040

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Microcontroller · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=231741&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [rp2040](../../navigation/functional_block/controller/microcontroller/rp2040/README.md) / [example_0020](../functional_block_controller_microcontroller_rp2040/example/example_0020/README.md)<br>↳ Local bypass · C1 100nF · +1V1 to GND<br>↳ Local bypass · C2 100nF · +1V1 to GND<br>↳ Local bypass · C3 1uF · +1V1 to GND | [U2 RP2040](https://oom.lt/electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040) · [C1 100nF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C2 100nF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C6 100nF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C7 100nF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C8 100nF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C9 100nF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C3 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |

<a name="circuit-6"></a>
### Linear regulator · U1 · XC6206P332MR

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Linear regulator · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=231741&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [xc6206](../../navigation/functional_block/power_supply/linear_regulator/xc6206/README.md) / [example_0002](../functional_block_power_supply_linear_regulator_xc6206/example/example_0002/README.md) | [U1 XC6206P332MR](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_torex_xc6206p332mr) · [C13 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) · [C14 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |

<a name="circuit-7"></a>
### Diode · D1 · D_Schottky

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Diode · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=231741&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0316](../functional_block_analog_diode/example/example_0316/README.md) | [D1 D_Schottky](https://oom.lt/electronic_diode_schottky_sod_123_ss14) |

<a name="circuit-8"></a>
### Rail bias · 2 × 1k · 2 × 5.1k

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Rail bias · R10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=231741&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0753](../functional_block_analog_rail_bias/example/example_0753/README.md) | R10 1k (unmatched) |
| [B10 · Rail bias · R11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=231741&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0754](../functional_block_analog_rail_bias/example/example_0754/README.md) | R11 1k (unmatched) |
| [B11 · Rail bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=231741&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0755](../functional_block_analog_rail_bias/example/example_0755/README.md) | [R3 5.1k](https://oom.lt/electronic_resistor_0402_5100_ohm) |
| [B12 · Rail bias · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=231741&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0756](../functional_block_analog_rail_bias/example/example_0756/README.md) | [R7 5.1k](https://oom.lt/electronic_resistor_0402_5100_ohm) |

<a name="circuit-9"></a>
### Resistor · 3 × 1k · 2 × 27R + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Resistor · R15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=231741&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0406](../functional_block_analog_resistor/example/example_0406/README.md) | [R15 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) |
| [B14 · Resistor · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=231741&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0407](../functional_block_analog_resistor/example/example_0407/README.md) | R8 1k (unmatched) |
| [B15 · Resistor · R9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=231741&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0408](../functional_block_analog_resistor/example/example_0408/README.md) | [R9 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) |
| [B16 · Resistor · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=231741&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0409](../functional_block_analog_resistor/example/example_0409/README.md) | [R4 27R](https://oom.lt/electronic_resistor_0402_27_ohm) |
| [B17 · Resistor · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=231741&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0410](../functional_block_analog_resistor/example/example_0410/README.md) | [R5 27R](https://oom.lt/electronic_resistor_0402_27_ohm) |
| [B18 · Resistor · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=231741&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0411](../functional_block_analog_resistor/example/example_0411/README.md) | [R6 5.1k](https://oom.lt/electronic_resistor_0402_5100_ohm) |

<a name="circuit-10"></a>
### GPIO header · 2 × 20 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B19 · GPIO header · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=231741&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1289](../functional_block_connector_header/example/example_1289/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [J3 Conn_01x20](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) |
| [B20 · GPIO header · J4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=231741&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1290](../functional_block_connector_header/example/example_1290/README.md)<br>J4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [J4 Conn_01x20](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) |

<a name="circuit-11"></a>
### SWD header · J5 · 3 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B21 · SWD header · J5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=231741&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [swd](../../navigation/functional_block/connector/header/swd/README.md) / [example_0011](../functional_block_connector_header_swd/example/example_0011/README.md)<br>J5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [swd](../../navigation/functional_block/connector/swd/README.md) / [header](../../navigation/functional_block/connector/swd/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/swd/header/2_54_mm/README.md) | [J5 Conn_01x03](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |

<a name="circuit-12"></a>
### Data only · JST SH · J6 · 3 pads · 1 mm

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Data only · JST SH · J6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=231741&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [example_0083](../functional_block_connector_jst/example/example_0083/README.md)<br>J6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [jst](../../navigation/functional_block/connector/data/jst/README.md) / [sh](../../navigation/functional_block/connector/data/jst/sh/README.md) / [1_mm](../../navigation/functional_block/connector/data/jst/sh/1_mm/README.md) | [J6 Conn_01x03_MountingPin](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_vertical_3_pin_jst_bm03b_srss_tb) |

<a name="circuit-13"></a>
### Switch · 2 × SW_Push

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Switch · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=231741&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0434](../functional_block_input_switch/example/example_0434/README.md) | [SW1 SW_Push](https://oom.lt/electronic_switch_tactile_surface_mount_xunpu_ts_1088_ar02016) |
| [B24 · Switch · SW2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=231741&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0435](../functional_block_input_switch/example/example_0435/README.md) | [SW2 SW_Push](https://oom.lt/electronic_switch_tactile_surface_mount_xunpu_ts_1088_ar02016) |

<a name="circuit-14"></a>
### Flash · U3 · W25Q16JVUXIQ

| Circuit and taxonomy | Components |
|---|---|
| [B25 · Flash · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=231741&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [flash](../../navigation/functional_block/memory/flash/README.md) / [example_0039](../functional_block_memory_flash/example/example_0039/README.md)<br>↳ Local bypass · C15 100nF · +3.3V to GND (inferred, 1.27 mm) | [U3 W25Q16JVUXIQ](https://oom.lt/electronic_ic_memory_spi_nor_flash_uson_8_winbond_w25q16jvuxiq) |
| [B29 · Local bypass for U3 (inferred) · C15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=231741&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0878](../functional_block_power_supply_bypass/example/example_0878/README.md) | [C15 100nF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-15"></a>
### +3.3V rail bypass · 4 × 100nF · 1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B26 · +3.3V rail bypass · C10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=231741&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0878](../functional_block_power_supply_bypass/example/example_0878/README.md) | [C10 100nF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B27 · +3.3V rail bypass · C11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=231741&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0878](../functional_block_power_supply_bypass/example/example_0878/README.md) | [C11 100nF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B28 · +3.3V rail bypass · C12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=231741&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0878](../functional_block_power_supply_bypass/example/example_0878/README.md) | [C12 100nF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B30 · +3.3V rail bypass · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=231741&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0878](../functional_block_power_supply_bypass/example/example_0878/README.md) | [C5 100nF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B31 · +3.3V rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=231741&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0879](../functional_block_power_supply_bypass/example/example_0879/README.md) | [C4 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |

<a name="circuit-16"></a>
### Test contacts · 14 × ~

| Circuit and taxonomy | Components |
|---|---|
| [B32 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=231741&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0435](../functional_block_test_contact/example/example_0435/README.md) | TP1 ~ (unmatched) |
| [B33 · Test contacts · TP10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=231741&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0436](../functional_block_test_contact/example/example_0436/README.md) | TP10 ~ (unmatched) |
| [B34 · Test contacts · TP11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=231741&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0437](../functional_block_test_contact/example/example_0437/README.md) | TP11 ~ (unmatched) |
| [B35 · Test contacts · TP12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=231741&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0438](../functional_block_test_contact/example/example_0438/README.md) | TP12 ~ (unmatched) |
| [B36 · Test contacts · TP13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=231741&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0439](../functional_block_test_contact/example/example_0439/README.md) | TP13 ~ (unmatched) |
| [B37 · Test contacts · TP14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=231741&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0440](../functional_block_test_contact/example/example_0440/README.md) | TP14 ~ (unmatched) |
| [B38 · Test contacts · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=231741&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0441](../functional_block_test_contact/example/example_0441/README.md) | TP2 ~ (unmatched) |
| [B39 · Test contacts · TP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=231741&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0442](../functional_block_test_contact/example/example_0442/README.md) | TP3 ~ (unmatched) |
| [B40 · Test contacts · TP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=231741&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0443](../functional_block_test_contact/example/example_0443/README.md) | TP4 ~ (unmatched) |
| [B41 · Test contacts · TP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=231741&block=B41)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0444](../functional_block_test_contact/example/example_0444/README.md) | TP5 ~ (unmatched) |
| [B42 · Test contacts · TP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=231741&block=B42)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0445](../functional_block_test_contact/example/example_0445/README.md) | TP6 ~ (unmatched) |
| [B43 · Test contacts · TP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=231741&block=B43)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0440](../functional_block_test_contact/example/example_0440/README.md) | TP7 ~ (unmatched) |
| [B44 · Test contacts · TP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=231741&block=B44)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0446](../functional_block_test_contact/example/example_0446/README.md) | TP8 ~ (unmatched) |
| [B45 · Test contacts · TP9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=231741&block=B45)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0447](../functional_block_test_contact/example/example_0447/README.md) | TP9 ~ (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

RP2040 U2 uses U3 serial flash. J5 and the J6 JST share both debug signals and the return.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

45 blocks · 227 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J3](oomp_normalized/presentation/functional_blocks.html#B19) | Pico low GPIO | GPIO0 through GPIO15 reach U2 interleaved with ground contacts. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B20) | Pico ADC and GPIO | GPIO16 through GPIO22 and GPIO26 through GPIO29 reach U2. Verify ADC0 to ADC3 loading and VBUS, VCC and 3.3V. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B21) | SWD debug | SWCLK and SWD join U2 and J6. Ground is the third contact. |
<!-- catalogue-blocks:end -->
