# Hardware/Qwiic Joystick_Eagle/Qwiic Joystick

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_qwiic_joystick_qwiic_joystick_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **15 of 18 eligible references (83.3%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 41 other references. The PCB contains 43 footprints. The last render placed 7 component models. Check model coverage for S1, J1, J4, U2, J6. The match total includes 6 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C4 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| H1, H2, H3, H4, H5, H6 | 6 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| J1, J4 | 2 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Right-angle Qwiic footprint matches four JST SH contacts and both mounting tabs. | placement_review |
| J2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R7 | 2 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R6 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R8 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J6 | AVR_SPI_PROG_3X2TESTPOINTS | 2X3_TEST_POINTS | No supported OOMP component family could be inferred. |
| S1 | JOYSTICK_THUMB | JOYSTICK | No supported OOMP component family could be inferred. |
| U2 | ATTINY85 | ATTINY85 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Qwiic_Joystick)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3d564) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_qwiic_joystick_qwiic_joystick_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [input](../../navigation/board_pattern/input/README.md) / [joystick](../../navigation/board_pattern/input/joystick/README.md) / [i2c](../../navigation/board_pattern/input/joystick/i2c/README.md) / [example_0001](../board_pattern_input_joystick_i2c/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Qwiic Joystick modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0655/README.md) |
| [Connector standard](../connector_standard/README.md) | [Qwiic](../connector_standard_i2c_qwiic/example/example_0160/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0302/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0528/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0590/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0229/README.md) |

[Qwiic · I²C](#circuit-1) | [Pullups · I²C](#circuit-2) | [Indicator](#circuit-3) | [Microcontroller](#circuit-4) | [Joystick](#circuit-5) | [3.3V rail bypass](#circuit-6) | [Debug port](#circuit-7) | [Reset bias](#circuit-8)

<a name="circuit-1"></a>
### Qwiic · I²C · J1 · QWIIC_CONNECTORJS-1MM

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Qwiic · I²C · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3d564&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [example_0134](../functional_block_connector_i2c_qwiic/example/example_0134/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [J1 QWIIC_CONNECTORJS-1MM](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J4 QWIIC_CONNECTORJS-1MM](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J2 CONN_041X04_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-2"></a>
### Pullups · I²C · R1 · 2.2k

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Pullups · I²C · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3d564&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0257](../functional_block_communication_i2c_pullups/example/example_0257/README.md) | [R1 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · [R7 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · JP7 JUMPER-SMT_3_2-NC_TRACE_NO-SILK (unmatched) |

<a name="circuit-3"></a>
### Indicator · D1 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3d564&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0300](../functional_block_indicator_status_power/example/example_0300/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R6 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-4"></a>
### Microcontroller · U2 · ATTINY85

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Microcontroller · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3d564&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [attiny85](../../navigation/functional_block/controller/microcontroller/attiny85/README.md) / [example_0010](../functional_block_controller_microcontroller_attiny85/example/example_0010/README.md) | U2 ATTINY85 (unmatched) |

<a name="circuit-5"></a>
### Joystick · S1 · JOYSTICK_THUMB

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Joystick · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3d564&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [joystick](../../navigation/functional_block/input/joystick/README.md) / [example_0014](../functional_block_input_joystick/example/example_0014/README.md) | S1 JOYSTICK_THUMB (unmatched) |

<a name="circuit-6"></a>
### 3.3V rail bypass · C4 · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · 3.3V rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3d564&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1051](../functional_block_power_supply_bypass/example/example_1051/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-7"></a>
### Debug port · J6 · AVR_SPI_PROG_3X2TESTPOINTS

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Debug port · J6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3d564&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debug_port](../../navigation/functional_block/programming/debug_port/README.md) / [example_0041](../functional_block_programming_debug_port/example/example_0041/README.md) | J6 AVR_SPI_PROG_3X2TESTPOINTS (unmatched) |

<a name="circuit-8"></a>
### Reset bias · R8 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Reset bias · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a3d564&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0142](../functional_block_programming_reset_bias/example/example_0142/README.md) | [R8 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J6 shares the two bus signals and MISO with joystick SELECT. R8 pulls reset high. S1 provides independent horizontal and vertical wipers.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

8 blocks · 49 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J2](oomp_normalized/presentation/functional_blocks.html#B1) | I²C access | Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA · connects to J1 QWIIC_CONNECTORJS-1MM / J4 QWIIC_CONNECTORJS-1MM |
<!-- catalogue-blocks:end -->
