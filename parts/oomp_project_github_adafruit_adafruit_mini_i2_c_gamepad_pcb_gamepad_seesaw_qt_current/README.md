# Gamepad Seesaw QT rev A

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_mini_i2_c_gamepad_pcb_gamepad_seesaw_qt_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_mini_i2_c_gamepad_pcb_gamepad_seesaw_qt_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **12 of 20 eligible references (60.0%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 50 other references. The PCB contains 47 footprints. The last render placed 7 component models. Check model coverage for D4, SW2, JOY2, SW4, SW1, SW6, SW3, X1, SW7. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C5 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| CONN3 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D3 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D4 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R6 | 2 | [`electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin`](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | placed |
| U$1, U$2, U$3, U$4 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| JOY2 | JOYSTICK_ANALOG_XY | JOYSTICK_ANALOG_MINITHM | No supported OOMP component family could be inferred. |
| SW1 | SJ_BUTTON | PUSHBUTTON_SMD_SJ | No supported OOMP component family could be inferred. |
| SW2 | SJ_BUTTON | PUSHBUTTON_SMD_SJ | No supported OOMP component family could be inferred. |
| SW3 | SJ_BUTTON | PUSHBUTTON_SMD_SJ | No supported OOMP component family could be inferred. |
| SW4 | SJ_BUTTON | PUSHBUTTON_SMD_SJ | No supported OOMP component family could be inferred. |
| SW6 | KMR2 | BTN_RKB2_4.6X2.8 | No supported OOMP component family could be inferred. |
| SW7 | KMR2 | BTN_RKB2_4.6X2.8 | No supported OOMP component family could be inferred. |
| X1 | ATTINY8X6_QFN | QFN20_3MM | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **243 DRC violations** (71 errors and 172 warnings) and **28 unconnected items**. 10 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-Mini-I2C-Gamepad-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26d0b0) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_mini_i2_c_gamepad_pcb_gamepad_seesaw_qt_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [input](../../navigation/board_pattern/input/README.md) / [gamepad](../../navigation/board_pattern/input/gamepad/README.md) / [example_0001](../board_pattern_input_gamepad/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Gamepad Seesaw QT modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0169/README.md) · [UPDI](../interface_programming_updi/example/example_0013/README.md) |
| [Connector standard](../connector_standard/README.md) | [STEMMA QT](../connector_standard_i2c_stemma_qt/example/example_0052/README.md) |
| [Component role](../component_role/README.md) | [Indicator LED](../component_role_indicator_led/example/example_0145/README.md) |

[I²C · JST SH](#circuit-1) | [Resistor network](#circuit-2) | [Microcontroller](#circuit-3) | [Address](#circuit-4) | [Status](#circuit-5) | [Joystick](#circuit-6) | [Switch](#circuit-7)

<a name="circuit-1"></a>
### I²C · JST SH · CONN3 · 4 pads · 1 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · I²C · JST SH · CONN3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26d0b0&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [stemma_qt](../../navigation/functional_block/connector/i2c/stemma_qt/README.md) / [example_0037](../functional_block_connector_i2c_stemma_qt/example/example_0037/README.md)<br>CONN3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [sh](../../navigation/functional_block/connector/i2c/jst/sh/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [updi](../../navigation/functional_block/connector/updi/README.md) / [header](../../navigation/functional_block/connector/updi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/updi/header/2_54_mm/README.md) | [CONN3 STEMMA_I2C_QT](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [JP2 HEADER-1X6ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-2"></a>
### Resistor network · 2 × 10K Pack

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Resistor network · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26d0b0&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0052](../functional_block_configuration_resistor_network/example/example_0052/README.md) | [R1 10K Pack](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) |
| [B3 · Resistor network · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26d0b0&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0053](../functional_block_configuration_resistor_network/example/example_0053/README.md) | [R6 10K Pack](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) |

<a name="circuit-3"></a>
### Microcontroller · X1 · ATTINY8X6_QFN

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Microcontroller · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26d0b0&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [attiny8](../../navigation/functional_block/controller/microcontroller/attiny8/README.md) / [example_0003](../functional_block_controller_microcontroller_attiny8/example/example_0003/README.md) | X1 ATTINY8X6_QFN (unmatched) · [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-4"></a>
### Address · 2 × SOLDERJUMPERCLOSED

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Address · SJ8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26d0b0&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0017](../functional_block_configuration_address/example/example_0017/README.md) | SJ8 SOLDERJUMPERCLOSED (unmatched) |
| [B6 · Address · SJ9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26d0b0&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0018](../functional_block_configuration_address/example/example_0018/README.md) | SJ9 SOLDERJUMPERCLOSED (unmatched) |

<a name="circuit-5"></a>
### Status · GREEN · Red

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Status · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26d0b0&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0126](../functional_block_indicator_status/example/example_0126/README.md) | [D3 GREEN](https://oom.lt/electronic_led_0603_green) |
| [B8 · Status · D4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26d0b0&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0127](../functional_block_indicator_status/example/example_0127/README.md) | [D4 Red](https://oom.lt/electronic_led_0603_red) |

<a name="circuit-6"></a>
### Joystick · JOY2 · JOYSTICK_ANALOG_XY

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Joystick · JOY2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26d0b0&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [joystick](../../navigation/functional_block/input/joystick/README.md) / [example_0002](../functional_block_input_joystick/example/example_0002/README.md) | JOY2 JOYSTICK_ANALOG_XY (unmatched) |

<a name="circuit-7"></a>
### Switch · 4 × SJ_BUTTON · 2 × KMR2

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Switch · SW6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26d0b0&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0079](../functional_block_input_switch/example/example_0079/README.md) | SW6 KMR2 (unmatched) |
| [B11 · Switch · SW7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26d0b0&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0080](../functional_block_input_switch/example/example_0080/README.md) | SW7 KMR2 (unmatched) |
| [B12 · Switch · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26d0b0&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0081](../functional_block_input_switch/example/example_0081/README.md) | SW1 SJ_BUTTON (unmatched) |
| [B13 · Switch · SW2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26d0b0&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0082](../functional_block_input_switch/example/example_0082/README.md) | SW2 SJ_BUTTON (unmatched) |
| [B14 · Switch · SW3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26d0b0&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0083](../functional_block_input_switch/example/example_0083/README.md) | SW3 SJ_BUTTON (unmatched) |
| [B15 · Switch · SW4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26d0b0&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0084](../functional_block_input_switch/example/example_0084/README.md) | SW4 SJ_BUTTON (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP2 adds IRQ and UPDI. JOY2 has independent X and Y wipers. R1 serves UPDI and address links. R6 serves SDA, SCL and the two LEDs.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

15 blocks · 83 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B1) | I²C access + UPDI programming | Exposes GND, IRQ, SCL, SDA, UPDI, VCC · connects to X1 ATTINY8X6_QFN / CONN3 STEMMA_I2C_QT |
<!-- catalogue-blocks:end -->
