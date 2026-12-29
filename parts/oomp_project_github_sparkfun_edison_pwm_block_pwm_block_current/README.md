# Hardware/PWM_Block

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

OOMP matched **33 of 34 eligible references (97.1%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 37 other references. The PCB contains 57 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3 | 3 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_diode_schottky_sma_diodes_incorporated_b340a_13_f`](https://oom.lt/electronic_diode_schottky_sma_diodes_incorporated_b340a_13_f) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| JP1, JP2, JP3, JP4, JP5, JP6, JP7, JP8 | 8 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP9 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_200000_ohm`](https://oom.lt/electronic_resistor_0603_200000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R7, R8, R9, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19 | 14 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U1 | 1 | [`electronic_ic_driver_led_pwm_16_channel_tssop_28_nxp_pca9685pw_118`](https://oom.lt/electronic_ic_driver_led_pwm_16_channel_tssop_28_nxp_pca9685pw_118) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| U2 | 1 | [`electronic_ic_interface_bidirectional_i2c_level_translator_vssop_8_texas_instruments_pca9306dcur`](https://oom.lt/electronic_ic_interface_bidirectional_i2c_level_translator_vssop_8_texas_instruments_pca9306dcur) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| U4 | 1 | [`electronic_connector_df40_0_4_mm_pitch_surface_mount_70_pin_plug_hirose_df40c_70dp_0_4v_51`](https://oom.lt/electronic_connector_df40_0_4_mm_pitch_surface_mount_70_pin_plug_hirose_df40c_70dp_0_4v_51) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U3 | EDISON_CONNECTOR_FULLMOUNTING_HOLES | EDISON_DAUGHTER | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Edison_PWM_Block)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fade8) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_edison_pwm_block_pwm_block_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [drive](../../navigation/board_pattern/drive/README.md) / [pwm](../../navigation/board_pattern/drive/pwm/README.md) / [example_0001](../board_pattern_drive_pwm/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="PWM Block modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0067/README.md) · [UART](../interface_digital_uart/example/example_0029/README.md) · [USB data](../interface_digital_usb/example/example_0020/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0032/README.md) |

[Pca9306](#circuit-1) | [Pwm](#circuit-2) | [Capacitor](#circuit-3) | [Diode](#circuit-4) | [Strap](#circuit-5) | [Power header](#circuit-6) | [Power and data header](#circuit-7) | [GPIO header](#circuit-8) | [Edison](#circuit-9)

<a name="circuit-1"></a>
### Pca9306 · U2 · PCA9306

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Pca9306 · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fade8&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [pca9306](../../navigation/functional_block/level_translation/integrated/pca9306/README.md) / [example_0002](../functional_block_level_translation_integrated_pca9306/example/example_0002/README.md) | [U2 PCA9306](https://oom.lt/electronic_ic_interface_bidirectional_i2c_level_translator_vssop_8_texas_instruments_pca9306dcur) · [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R3 200k](https://oom.lt/electronic_resistor_0603_200000_ohm) · R4 DNP (unmatched) · R5 DNP (unmatched) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-2"></a>
### Pwm · U1 · PCA9685

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Pwm · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fade8&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [pwm](../../navigation/functional_block/controller/pwm/README.md) / [pca9685](../../navigation/functional_block/controller/pwm/pca9685/README.md) / [example_0006](../functional_block_controller_pwm_pca9685/example/example_0006/README.md) | [U1 PCA9685](https://oom.lt/electronic_ic_driver_led_pwm_16_channel_tssop_28_nxp_pca9685pw_118) · SJ1 JUMPER-PAD-2-NOYES_SILK (unmatched) · SJ2 JUMPER-PAD-2-NOYES_SILK (unmatched) · SJ3 JUMPER-PAD-2-NOYES_SILK (unmatched) · SJ4 JUMPER-PAD-2-NOYES_SILK (unmatched) · SJ5 JUMPER-PAD-2-NOYES_SILK (unmatched) · SJ6 JUMPER-PAD-2-NOYES_SILK (unmatched) · [R6 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · [R7 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · [R8 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · [R9 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · [R10 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · [R11 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · [R12 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · [R13 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · [R14 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · [R15 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · [R16 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · [R17 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · [R18 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · [R19 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-3"></a>
### Capacitor · 2 × 0.1uF

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Capacitor · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fade8&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1357](../functional_block_analog_capacitor/example/example_1357/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B4 · Capacitor · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fade8&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1357](../functional_block_analog_capacitor/example/example_1357/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-4"></a>
### Diode · D1 · B340A

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Diode · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fade8&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0343](../functional_block_analog_diode/example/example_0343/README.md) | [D1 B340A](https://oom.lt/electronic_diode_schottky_sma_diodes_incorporated_b340a_13_f) |

<a name="circuit-5"></a>
### Strap · SJ7 · VIN_ENABLE

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Strap · SJ7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fade8&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0489](../functional_block_configuration_strap/example/example_0489/README.md) | SJ7 VIN_ENABLE (unmatched) |

<a name="circuit-6"></a>
### Power header · JP9 · 2 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Power header · JP9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fade8&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2470](../functional_block_connector_header/example/example_2470/README.md)<br>JP9 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP9 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-7"></a>
### Power and data header · 8 × 3 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Power and data header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fade8&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1393](../functional_block_connector_header/example/example_1393/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP1 M03PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B9 · Power and data header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fade8&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1400](../functional_block_connector_header/example/example_1400/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP2 M03PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B10 · Power and data header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fade8&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1394](../functional_block_connector_header/example/example_1394/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP3 M03PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B11 · Power and data header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fade8&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1395](../functional_block_connector_header/example/example_1395/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP4 M03PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B12 · Power and data header · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fade8&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1396](../functional_block_connector_header/example/example_1396/README.md)<br>JP5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP5 M03PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B13 · Power and data header · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fade8&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1397](../functional_block_connector_header/example/example_1397/README.md)<br>JP6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP6 M03PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B14 · Power and data header · JP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fade8&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1398](../functional_block_connector_header/example/example_1398/README.md)<br>JP7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP7 M03PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B15 · Power and data header · JP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fade8&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1399](../functional_block_connector_header/example/example_1399/README.md)<br>JP8 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP8 M03PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |

<a name="circuit-8"></a>
### GPIO header · U4 · 2 × 37 · 0.4 mm

| Circuit and taxonomy | Components |
|---|---|
| [B16 · GPIO header · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fade8&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [edison](../../navigation/functional_block/connector/header/edison/README.md) / [example_0001](../functional_block_connector_header_edison/example/example_0001/README.md)<br>U4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [0_4_mm](../../navigation/functional_block/connector/gpio/header/0_4_mm/README.md) / [dual_row](../../navigation/functional_block/connector/gpio/header/0_4_mm/dual_row/README.md) | [U4 EDISON_CONNECTOR_FULLHEADER](https://oom.lt/electronic_connector_df40_0_4_mm_pitch_surface_mount_70_pin_plug_hirose_df40c_70dp_0_4v_51) |

<a name="circuit-9"></a>
### Edison · U3 · EDISON_CONNECTOR_FULLMOUNTING_HOLES

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Edison · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fade8&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [host](../../navigation/functional_block/connector/host/README.md) / [edison](../../navigation/functional_block/connector/host/edison/README.md) / [example_0002](../functional_block_connector_host_edison/example/example_0002/README.md) | U3 EDISON_CONNECTOR_FULLMOUNTING_HOLES (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

PCA9685 runs on VSYS. Channels 0-7 have VCC pulls and headers. CH8-15 stay open. SJ7 offers a diode path from VSYS. R4/R5 marked DNP.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

17 blocks · 254 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP9](oomp_normalized/presentation/functional_blocks.html#B7) | Channel supply | VCC and ground feed the eight output rows. Check D1 and SJ7 before external supply use. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B8) | PWM 0 | Access U1 CH0 with R13 to VCC, plus VCC and ground. Check the SJ7 supply path. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B9) | PWM 1 | Access U1 CH1 with R12 to VCC, plus VCC and ground. Check the SJ7 supply path. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B10) | PWM 2 | Access U1 CH2 with R11 to VCC, plus VCC and ground. Check the SJ7 supply path. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B11) | PWM 3 | Access U1 CH3 with R10 to VCC, plus VCC and ground. Check the SJ7 supply path. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B12) | PWM 4 | Access U1 CH4 with R9 to VCC, plus VCC and ground. Check the SJ7 supply path. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B13) | PWM 5 | Access U1 CH5 with R8 to VCC, plus VCC and ground. Check the SJ7 supply path. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B14) | PWM 6 | Access U1 CH6 with R7 to VCC, plus VCC and ground. Check the SJ7 supply path. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B15) | PWM 7 | Access U1 CH7 with R6 to VCC, plus VCC and ground. Check the SJ7 supply path. |
| [U4](oomp_normalized/presentation/functional_blocks.html#B16) | Edison expansion stack | Passes GP lines, I2C1/6, SPI2, UART1/2, I2S2, SD, clocks, USB and supply controls to the next block. GP19/20 reach U2. |
<!-- catalogue-blocks:end -->
