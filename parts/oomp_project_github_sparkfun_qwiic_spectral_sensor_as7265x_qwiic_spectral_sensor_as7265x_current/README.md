# Hardware/Qwiic_Spectral_Sensor-AS7265x

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_qwiic_spectral_sensor_as7265x_qwiic_spectral_sensor_as7265x_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **30 of 40 eligible references (75.0%)**. Those matches cover 14 distinct catalogue entries. The matcher excluded 85 other references. The PCB contains 95 footprints. The last render placed 24 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C4, C6 | 3 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3, C5, C7 | 3 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D3 | 1 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D4 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| H1, H2, H3, H4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| J1, J4 | 2 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Right-angle Qwiic footprint matches four JST SH contacts and both mounting tabs. | placement_review |
| J2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J8 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R3, R4, R5, R7, R8 | 6 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R9, R10, R11, R12 | 4 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BULB1 | LEDNS | LED_5MM_NOSILK | Component family was inferred, but package size was not. |
| BULB2 | — | LED_5MM_NOSILK | Component family was inferred, but package size was not. |
| BULB3 | — | LED_5MM_NOSILK | Component family was inferred, but package size was not. |
| D2 | 5700k | SUPER_BRIGHT_SMD_LED_3014 | Component family was inferred, but package size was not. |
| D5 | UV | PLCC-2 | Component family was inferred, but package size was not. |
| J5 | Flash Programming | 2X3_TEST_POINTS | No supported OOMP component family could be inferred. |
| U1 | AS72651 | LGA20 | No supported OOMP component family could be inferred. |
| U2 | 4MB Flash | SO08 | No supported OOMP component family could be inferred. |
| U3 | AS72652 | LGA20 | No supported OOMP component family could be inferred. |
| U4 | AS72653 | LGA20 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Qwiic_Spectral_Sensor_AS7265x)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2e133d) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_qwiic_spectral_sensor_as7265x_qwiic_spectral_sensor_as7265x_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [optical](../../navigation/board_pattern/sensor/optical/README.md) / [sparkfun](../../navigation/board_pattern/sensor/optical/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Qwiic Spectral Sensor AS7265x modules">](oomp_normalized/presentation/module_square.svg)

[Sensor](#sensor-blocks) | [Lighting](#lighting-blocks) | [Connector](#connector-blocks) | [Communication](#communication-blocks) | [Indicator](#indicator-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Memory](#memory-blocks) | [Power supply](#power-supply-blocks) | [Programming](#programming-blocks) | [Test](#test-blocks)

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · AS72652](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2e133d&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [optical](../../navigation/functional_block/sensor/optical/README.md) / [as72652](../../navigation/functional_block/sensor/optical/as72652/README.md) / [sparkfun](../../navigation/functional_block/sensor/optical/as72652/sparkfun/README.md) / [spar_2e133d](../../navigation/functional_block/sensor/optical/as72652/sparkfun/spar_2e133d/README.md) | U3 AS72652 (unmatched) · [R1 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R5 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C5 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |
| [B2 · AS72653](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2e133d&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [optical](../../navigation/functional_block/sensor/optical/README.md) / [as72653](../../navigation/functional_block/sensor/optical/as72653/README.md) / [sparkfun](../../navigation/functional_block/sensor/optical/as72653/sparkfun/README.md) / [spar_2e133d](../../navigation/functional_block/sensor/optical/as72653/sparkfun/spar_2e133d/README.md) | U4 AS72653 (unmatched) · [R7 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R8 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [C6 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C7 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |
| [B10 · AS72651](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2e133d&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [optical](../../navigation/functional_block/sensor/optical/README.md) / [as72651](../../navigation/functional_block/sensor/optical/as72651/README.md) / [sparkfun](../../navigation/functional_block/sensor/optical/as72651/sparkfun/README.md) / [spar_2e133d](../../navigation/functional_block/sensor/optical/as72651/sparkfun/spar_2e133d/README.md) | U1 AS72651 (unmatched) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C3 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |

### Lighting blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Illumination 1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2e133d&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [illumination](../../navigation/functional_block/lighting/illumination/README.md) / [sparkfun](../../navigation/functional_block/lighting/illumination/sparkfun/README.md) / [spar_2e133d](../../navigation/functional_block/lighting/illumination/sparkfun/spar_2e133d/README.md) | D2 5700k (unmatched) · BULB1 LEDNS (unmatched) · JP4 JUMPER-SMT_2_NC_TRACE_NO-SILK (unmatched) |
| [B4 · Illumination 2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2e133d&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [illumination](../../navigation/functional_block/lighting/illumination/README.md) / [sparkfun](../../navigation/functional_block/lighting/illumination/sparkfun/README.md) / [spar_2e133d_b4](../../navigation/functional_block/lighting/illumination/sparkfun/spar_2e133d_b4/README.md) | [D3 IR](https://oom.lt/electronic_led_0603) · BULB2 LEDNS (unmatched) · JP5 JUMPER-SMT_2_NC_TRACE_NO-SILK (unmatched) |
| [B5 · Illumination 3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2e133d&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [illumination](../../navigation/functional_block/lighting/illumination/README.md) / [sparkfun](../../navigation/functional_block/lighting/illumination/sparkfun/README.md) / [spar_2e133d_b5](../../navigation/functional_block/lighting/illumination/sparkfun/spar_2e133d_b5/README.md) | D5 UV (unmatched) · BULB3 LEDNS (unmatched) · JP3 JUMPER-SMT_2_NC_TRACE_NO-SILK (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · I2C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2e133d&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [sparkfun](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/README.md) / [spar_2e133d](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/spar_2e133d/README.md) | [J1 QWIIC_CONNECTORJS-1MM](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) (candidate) · [J4 QWIIC_CONNECTORJS-1MM](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) (candidate) · [J8 PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) · [J2 Serial Interface](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B14 · Interrupt and reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2e133d&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_80ec79](../../navigation/functional_block/connector/header/sparkfun/spar_80ec79/README.md) | [J3 CONN_021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2e133d&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [sparkfun](../../navigation/functional_block/communication/i2c/pullups/sparkfun/README.md) / [spar_2e133d](../../navigation/functional_block/communication/i2c/pullups/sparkfun/spar_2e133d/README.md) | [R11 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · [R12 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · JP1 JUMPER-SMT_3_2-NC_TRACE_SILK (unmatched) |
| [B9 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2e133d&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [sparkfun](../../navigation/functional_block/communication/i2c/pullups/sparkfun/README.md) / [spar_2e133d_b9](../../navigation/functional_block/communication/i2c/pullups/sparkfun/spar_2e133d_b9/README.md) | [R10 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · [R9 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2e133d&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_ae8db1](../../navigation/functional_block/indicator/status/power/sparkfun/spar_ae8db1/README.md) | [D4 RED](https://oom.lt/electronic_led_0603_red) · [R2 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · JP7 JUMPER-SMT_2_NC_TRACE_NO-SILK (unmatched) |
| [B15 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2e133d&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/sparkfun/README.md) / [spar_2e133d](../../navigation/functional_block/indicator/status/sparkfun/spar_2e133d/README.md) | [D1 BLUE](https://oom.lt/electronic_led_0603_blue) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2e133d&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_2e133d](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_2e133d/README.md) | [R3 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B12 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2e133d&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_b7dc4d](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_b7dc4d/README.md) | [R4 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2e133d&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_2e133d](../../navigation/functional_block/configuration/strap/sparkfun/spar_2e133d/README.md) | JP2 JUMPER-SMT_2_NO_SILK (unmatched) |

### Memory blocks

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Flash](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2e133d&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [flash](../../navigation/functional_block/memory/flash/README.md) / [sparkfun](../../navigation/functional_block/memory/flash/sparkfun/README.md) / [spar_80ec79](../../navigation/functional_block/memory/flash/sparkfun/spar_80ec79/README.md) | U2 4MB Flash (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2e133d&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_80ec79](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_80ec79/README.md) | [C1 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Test points](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2e133d&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [test_points](../../navigation/functional_block/programming/test_points/README.md) / [sparkfun](../../navigation/functional_block/programming/test_points/sparkfun/README.md) / [spar_2e133d](../../navigation/functional_block/programming/test_points/sparkfun/spar_2e133d/README.md) | J5 Flash Programming (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2e133d&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_2e133d](../../navigation/functional_block/test/contact/sparkfun/spar_2e133d/README.md) | TP1 TEST-POINT3 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U2 AT25SF041 is labelled 4MB but the sheet says 4mbit. Capacity remains unconfirmed. J5 is a flash test pattern. Hold U1 in reset for programming per source.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

19 blocks · 138 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J8](oomp_normalized/presentation/functional_blocks.html#B6) | Sensor serial access | RX/SCL and TX/SDA reach U1 and J1/J4 with 3.3V and ground. For UART the source specifies closing JP2 and clearing JP1. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B6) | Sensor serial access | RX/SCL and TX/SDA reach U1 and J1/J4 with 3.3V and ground. For UART the source specifies closing JP2 and clearing JP1. Two spare pads. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B14) | Interrupt and reset | INT reaches U1. RST reaches U1 and U4 with pull-up R4. |
<!-- catalogue-blocks:end -->
