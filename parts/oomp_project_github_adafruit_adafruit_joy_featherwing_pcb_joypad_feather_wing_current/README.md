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

OOMP matched **5 of 14 eligible references (35.7%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 32 other references. The PCB contains 32 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| D1 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R5 | 2 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| DOWN0 | 6mm | EVQ-Q2_SMALLER | Component family was inferred, but package size was not. |
| IC1 | ATSAMD09D14A-MU | QFN24_4MM | No supported OOMP component family could be inferred. |
| JOY1 | JOYSTICK_ANALOG_XY | JOYSTICK_ANALOG_MINITHM | No supported OOMP component family could be inferred. |
| LEFT0 | 6mm | EVQ-Q2_SMALLER | No supported OOMP component family could be inferred. |
| MS1 | FEATHERWING | FEATHERWING | No supported OOMP component family could be inferred. |
| RIGHT0 | 6mm | EVQ-Q2_SMALLER | PCB pad count or mounting type conflicts with the inferred part. |
| SW6 | KMR2 | BTN_KMR2_4.6X2.8 | No supported OOMP component family could be inferred. |
| SW7 | KMR2 | BTN_KMR2_4.6X2.8 | No supported OOMP component family could be inferred. |
| UP0 | 6mm | EVQ-Q2_SMALLER | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Joy-Featherwing-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4d705) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_joy_featherwing_pcb_joypad_feather_wing_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [input](../../navigation/board_pattern/input/README.md) / [shield](../../navigation/board_pattern/input/shield/README.md) / [joystick](../../navigation/board_pattern/input/shield/joystick/README.md) / [adafruit](../../navigation/board_pattern/input/shield/joystick/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Joypad Feather Wing modules">](oomp_normalized/presentation/module_square.svg)

[Indicator](#indicator-blocks) | [Communication](#communication-blocks) | [Controller](#controller-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks) | [Test](#test-blocks)

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4d705&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_d4d705](../../navigation/functional_block/indicator/activity/adafruit/adaf_d4d705/README.md) | [D1 RED](https://oom.lt/electronic_led_0805_red) · [R2 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4d705&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [adafruit](../../navigation/functional_block/communication/i2c/pullups/adafruit/README.md) / [adaf_d4d705](../../navigation/functional_block/communication/i2c/pullups/adafruit/adaf_d4d705/README.md) | [R3 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R4 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · ATSAMD09D14A-MU](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4d705&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atsamd09](../../navigation/functional_block/controller/microcontroller/atsamd09/README.md) / [adafruit](../../navigation/functional_block/controller/microcontroller/atsamd09/adafruit/README.md) / [adaf_d4d705](../../navigation/functional_block/controller/microcontroller/atsamd09/adafruit/adaf_d4d705/README.md) | IC1 ATSAMD09D14A-MU (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4d705&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_d4d705](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_d4d705/README.md) | [R5 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4d705&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_d4d705](../../navigation/functional_block/configuration/strap/adafruit/adaf_d4d705/README.md) | SJ1 SOLDERJUMPER (unmatched) |
| [B6 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4d705&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_d4d705_b6](../../navigation/functional_block/configuration/strap/adafruit/adaf_d4d705_b6/README.md) | SJ2 SOLDERJUMPER (unmatched) |
| [B7 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4d705&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_d4d705_b7](../../navigation/functional_block/configuration/strap/adafruit/adaf_d4d705_b7/README.md) | SJ3 SOLDERJUMPER (unmatched) |
| [B8 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4d705&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_d4d705_b8](../../navigation/functional_block/configuration/strap/adafruit/adaf_d4d705_b8/README.md) | SJ4 SOLDERJUMPER (unmatched) |
| [B9 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4d705&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_d4d705_b9](../../navigation/functional_block/configuration/strap/adafruit/adaf_d4d705_b9/README.md) | SJ5 SOLDERJUMPER (unmatched) |
| [B10 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4d705&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_d4d705_b10](../../navigation/functional_block/configuration/strap/adafruit/adaf_d4d705_b10/README.md) | SJ6 SOLDERJUMPER (unmatched) |
| [B11 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4d705&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_d4d705_b11](../../navigation/functional_block/configuration/strap/adafruit/adaf_d4d705_b11/README.md) | SJ7 SOLDERJUMPER (unmatched) |
| [B12 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4d705&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_00503b](../../navigation/functional_block/configuration/strap/adafruit/adaf_00503b/README.md) | SJ8 SOLDERJUMPER (unmatched) |
| [B13 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4d705&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_00503b_b11](../../navigation/functional_block/configuration/strap/adafruit/adaf_00503b_b11/README.md) | SJ9 SOLDERJUMPER (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Feather](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4d705&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [feather](../../navigation/functional_block/connector/feather/README.md) / [adafruit](../../navigation/functional_block/connector/feather/adafruit/README.md) / [adaf_d4d705](../../navigation/functional_block/connector/feather/adafruit/adaf_d4d705/README.md) | MS1 FEATHERWING (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Joystick](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4d705&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [joystick](../../navigation/functional_block/input/joystick/README.md) / [adafruit](../../navigation/functional_block/input/joystick/adafruit/README.md) / [adaf_d4d705](../../navigation/functional_block/input/joystick/adafruit/adaf_d4d705/README.md) | JOY1 JOYSTICK_ANALOG_XY (unmatched) |
| [B16 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4d705&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_d4d705](../../navigation/functional_block/input/switch/adafruit/adaf_d4d705/README.md) | DOWN0 6mm (unmatched) |
| [B17 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4d705&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_d4d705_b17](../../navigation/functional_block/input/switch/adafruit/adaf_d4d705_b17/README.md) | LEFT0 6mm (unmatched) |
| [B18 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4d705&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_d4d705_b18](../../navigation/functional_block/input/switch/adafruit/adaf_d4d705_b18/README.md) | RIGHT0 6mm (unmatched) |
| [B19 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4d705&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_d4d705_b19](../../navigation/functional_block/input/switch/adafruit/adaf_d4d705_b19/README.md) | UP0 6mm (unmatched) |
| [B20 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4d705&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_d4d705_b20](../../navigation/functional_block/input/switch/adafruit/adaf_d4d705_b20/README.md) | SW6 KMR2 (unmatched) |
| [B21 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4d705&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_b35e43](../../navigation/functional_block/input/switch/adafruit/adaf_b35e43/README.md) | SW7 KMR2 (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4d705&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_00503b](../../navigation/functional_block/test/contact/adafruit/adaf_00503b/README.md) | TP1 TESTPOINTROUND2MM (unmatched) |
| [B23 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4d705&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_00503b_b19](../../navigation/functional_block/test/contact/adafruit/adaf_00503b_b19/README.md) | TP2 TESTPOINTROUND2MM (unmatched) |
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
