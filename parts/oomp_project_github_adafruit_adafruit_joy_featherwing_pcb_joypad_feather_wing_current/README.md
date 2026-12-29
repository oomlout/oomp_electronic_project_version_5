# Joypad FeatherWing rev C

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

OOMP matched **11 of 14 eligible references (78.6%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 32 other references. The PCB contains 32 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| D1 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| DOWN0, LEFT0, RIGHT0, UP0 | 4 | [`electronic_switch_tactile_surface_mount_panasonic_evq_q2k02w`](https://oom.lt/electronic_switch_tactile_surface_mount_panasonic_evq_q2k02w) | EVQ-Q2 contact map consistent, probable geometry. Representative family only. | awaiting render |
| R2, R5 | 2 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| SW6, SW7 | 2 | [`electronic_switch_tactile_surface_mount_ck_kmr221nglfs`](https://oom.lt/electronic_switch_tactile_surface_mount_ck_kmr221nglfs) | KMR2 contact map consistent, probable geometry. Representative family only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC1 | ATSAMD09D14A-MU | QFN24_4MM | Numbered PCB contacts differ from catalogue pins. Check tabs and exposed pads. |
| JOY1 | JOYSTICK_ANALOG_XY | JOYSTICK_ANALOG_MINITHM | No supported OOMP component family could be inferred. |
| MS1 | FEATHERWING | FEATHERWING | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Joy-Featherwing-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4d705) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_joy_featherwing_pcb_joypad_feather_wing_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [input](../../navigation/board_pattern/input/README.md) / [joystick](../../navigation/board_pattern/input/joystick/README.md) / [example_0008](../board_pattern_input_joystick/example/example_0008/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Joypad Feather Wing modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0848/README.md) · [USB data](../interface_digital_usb/example/example_0307/README.md) · [SWD](../interface_programming_swd/example/example_0129/README.md) |
| [Form factor](../form_factor/README.md) | [FeatherWing](../form_factor_feather_wing/example/example_0035/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0404/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0693/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0771/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0273/README.md) |

[Activity](#circuit-1) | [Pullups · I²C](#circuit-2) | [Microcontroller](#circuit-3) | [Rail bias](#circuit-4) | [Strap](#circuit-5) | [I²C header](#circuit-6) | [Joystick](#circuit-7) | [Switch](#circuit-8) | [Test contacts](#circuit-9)

<a name="circuit-1"></a>
### Activity · D1 · RED

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Activity · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4d705&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0293](../functional_block_indicator_activity/example/example_0293/README.md) | [D1 RED](https://oom.lt/electronic_led_0805_red) · [R2 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-2"></a>
### Pullups · I²C · R3 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Pullups · I²C · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4d705&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0073](../functional_block_communication_i2c_pullups/example/example_0073/README.md) | [R3 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R4 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-3"></a>
### Microcontroller · IC1 · ATSAMD09D14A-MU

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Microcontroller · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4d705&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atsamd09](../../navigation/functional_block/controller/microcontroller/atsamd09/README.md) / [example_0001](../functional_block_controller_microcontroller_atsamd09/example/example_0001/README.md) | [IC1 ATSAMD09D14A-MU](https://oom.lt/electronic_ic_microcontroller_arm_cortex_m0_plus_qfn_24_microchip_atsamd09d14a_mut) (candidate) |

<a name="circuit-4"></a>
### Rail bias · R5 · 1k

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Rail bias · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4d705&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0593](../functional_block_analog_rail_bias/example/example_0593/README.md) | [R5 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-5"></a>
### Strap · 9 × SOLDERJUMPER

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Strap · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4d705&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0336](../functional_block_configuration_strap/example/example_0336/README.md) | SJ1 SOLDERJUMPER (unmatched) |
| [B6 · Strap · SJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4d705&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0339](../functional_block_configuration_strap/example/example_0339/README.md) | SJ2 SOLDERJUMPER (unmatched) |
| [B7 · Strap · SJ3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4d705&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0340](../functional_block_configuration_strap/example/example_0340/README.md) | SJ3 SOLDERJUMPER (unmatched) |
| [B8 · Strap · SJ4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4d705&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0341](../functional_block_configuration_strap/example/example_0341/README.md) | SJ4 SOLDERJUMPER (unmatched) |
| [B9 · Strap · SJ5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4d705&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0342](../functional_block_configuration_strap/example/example_0342/README.md) | SJ5 SOLDERJUMPER (unmatched) |
| [B10 · Strap · SJ6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4d705&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0337](../functional_block_configuration_strap/example/example_0337/README.md) | SJ6 SOLDERJUMPER (unmatched) |
| [B11 · Strap · SJ7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4d705&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0338](../functional_block_configuration_strap/example/example_0338/README.md) | SJ7 SOLDERJUMPER (unmatched) |
| [B12 · Strap · SJ8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4d705&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0001](../functional_block_configuration_strap/example/example_0001/README.md) | SJ8 SOLDERJUMPER (unmatched) |
| [B13 · Strap · SJ9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4d705&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0002](../functional_block_configuration_strap/example/example_0002/README.md) | SJ9 SOLDERJUMPER (unmatched) |

<a name="circuit-6"></a>
### I²C header · MS1 · 30 pads

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B14 · I²C header · MS1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4d705&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [feather](../../navigation/functional_block/connector/feather/README.md) / [example_0027](../functional_block_connector_feather/example/example_0027/README.md)<br>MS1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) | MS1 FEATHERWING (unmatched) |

<a name="circuit-7"></a>
### Joystick · JOY1 · JOYSTICK_ANALOG_XY

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Joystick · JOY1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4d705&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [joystick](../../navigation/functional_block/input/joystick/README.md) / [example_0009](../functional_block_input_joystick/example/example_0009/README.md) | JOY1 JOYSTICK_ANALOG_XY (unmatched) |

<a name="circuit-8"></a>
### Switch · 4 × 6mm · 2 × KMR2

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Switch · DOWN0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4d705&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0352](../functional_block_input_switch/example/example_0352/README.md) | [DOWN0 6mm](https://oom.lt/electronic_switch_tactile_surface_mount_panasonic_evq_q2k02w) |
| [B17 · Switch · LEFT0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4d705&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0353](../functional_block_input_switch/example/example_0353/README.md) | [LEFT0 6mm](https://oom.lt/electronic_switch_tactile_surface_mount_panasonic_evq_q2k02w) |
| [B18 · Switch · RIGHT0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4d705&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0354](../functional_block_input_switch/example/example_0354/README.md) | [RIGHT0 6mm](https://oom.lt/electronic_switch_tactile_surface_mount_panasonic_evq_q2k02w) |
| [B19 · Switch · UP0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4d705&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0355](../functional_block_input_switch/example/example_0355/README.md) | [UP0 6mm](https://oom.lt/electronic_switch_tactile_surface_mount_panasonic_evq_q2k02w) |
| [B20 · Switch · SW6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4d705&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0356](../functional_block_input_switch/example/example_0356/README.md) | [SW6 KMR2](https://oom.lt/electronic_switch_tactile_surface_mount_ck_kmr221nglfs) |
| [B21 · Switch · SW7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4d705&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0300](../functional_block_input_switch/example/example_0300/README.md) | [SW7 KMR2](https://oom.lt/electronic_switch_tactile_surface_mount_ck_kmr221nglfs) |

<a name="circuit-9"></a>
### Test contacts · 2 × TESTPOINTROUND2MM

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4d705&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0001](../functional_block_test_contact/example/example_0001/README.md) | TP1 TESTPOINTROUND2MM (unmatched) |
| [B23 · Test contacts · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4d705&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0002](../functional_block_test_contact/example/example_0002/README.md) | TP2 TESTPOINTROUND2MM (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

The SAMD09 reads buttons and the stick. SJ1–7 offer host connections to PA04_A2. SJ8/9 strap PA17 and PA16. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

23 blocks · 113 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [MS1](oomp_normalized/presentation/functional_blocks.html#B14) | Feather joystick interface | PA22_SDA and PA23_SCL share the rows with reset, supply and ground. |
<!-- catalogue-blocks:end -->
