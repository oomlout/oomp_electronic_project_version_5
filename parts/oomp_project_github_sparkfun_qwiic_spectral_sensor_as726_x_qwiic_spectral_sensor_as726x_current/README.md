# Hardware/Qwiic_Spectral_Sensor-AS726x

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_qwiic_spectral_sensor_as726_x_qwiic_spectral_sensor_as726x_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **14 of 22 eligible references (63.6%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 38 other references. The PCB contains 32 footprints. The last render placed 10 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3 | 1 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| H2, H4 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| J1, J4 | 2 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Right-angle Qwiic footprint matches four JST SH contacts and both mounting tabs. | placement_review |
| J3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J8 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R4 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R13, R14 | 2 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D2 | White, 60mA | SUPER_BRIGHT_SMD_LED_3014 | Component family was inferred, but package size was not. |
| D4 | Incandescent | LED_5MM_NOSILK | Component family was inferred, but package size was not. |
| J2 | Serial Interface | FTDI_BASIC | No supported OOMP component family could be inferred. |
| J5 | Flash Programming | 2X3_TEST_POINTS | No supported OOMP component family could be inferred. |
| JP1 | JUMPER-SMT_3_2-NC_PASTE_SILK | SMT-JUMPER_3_2-NC_PASTE_SILK | No supported OOMP component family could be inferred. |
| JP4 | JUMPER-SMT_2_NC_PASTE_NO-SILK | SMT-JUMPER_2_NC_PASTE_NO-SILK | No supported OOMP component family could be inferred. |
| U1 | IR | LGA20 | No supported OOMP component family could be inferred. |
| U3 | 4MB Flash | SO08 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Qwiic_Spectral_Sensor_AS726X)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80ec79) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_qwiic_spectral_sensor_as726_x_qwiic_spectral_sensor_as726x_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor_breakout](../../navigation/board_pattern/sensor_breakout/README.md) / [i2c](../../navigation/board_pattern/sensor_breakout/i2c/README.md) / [sparkfun](../../navigation/board_pattern/sensor_breakout/i2c/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Qwiic Spectral Sensor AS726x modules">](oomp_normalized/presentation/module_square.svg)

[Connector](#connector-blocks) | [Communication](#communication-blocks) | [Sensor](#sensor-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Indicator](#indicator-blocks) | [Memory](#memory-blocks) | [Power supply](#power-supply-blocks) | [Test](#test-blocks)

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · I2C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80ec79&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [sparkfun](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/README.md) / [spar_80ec79](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/spar_80ec79/README.md) | [J1 Qwiic Right Angle](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J4 Qwiic Right Angle](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J8 I2C_STANDARD_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B8 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80ec79&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_80ec79](../../navigation/functional_block/connector/contact/sparkfun/spar_80ec79/README.md) | J2 Serial Interface (unmatched) |
| [B9 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80ec79&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_80ec79](../../navigation/functional_block/connector/header/sparkfun/spar_80ec79/README.md) | [J3 CONN_021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80ec79&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [sparkfun](../../navigation/functional_block/communication/i2c/pullups/sparkfun/README.md) / [spar_80ec79](../../navigation/functional_block/communication/i2c/pullups/sparkfun/spar_80ec79/README.md) | [R13 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R14 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · JP1 JUMPER-SMT_3_2-NC_PASTE_SILK (unmatched) |

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · IR](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80ec79&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [optical](../../navigation/functional_block/sensor/optical/README.md) / [as726x](../../navigation/functional_block/sensor/optical/as726x/README.md) / [sparkfun](../../navigation/functional_block/sensor/optical/as726x/sparkfun/README.md) / [spar_80ec79](../../navigation/functional_block/sensor/optical/as726x/sparkfun/spar_80ec79/README.md) | U1 IR (unmatched) · [C3 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80ec79&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_80ec79](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_80ec79/README.md) | [R3 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B5 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80ec79&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_b7dc4d](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_b7dc4d/README.md) | [R4 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80ec79&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_80ec79](../../navigation/functional_block/configuration/strap/sparkfun/spar_80ec79/README.md) | JP4 JUMPER-SMT_2_NC_PASTE_NO-SILK (unmatched) |
| [B7 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80ec79&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_80ec79_b7](../../navigation/functional_block/configuration/strap/sparkfun/spar_80ec79_b7/README.md) | JP2 JUMPER-SMT_2_NO_SILK (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80ec79&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/sparkfun/README.md) / [spar_80ec79](../../navigation/functional_block/indicator/status/sparkfun/spar_80ec79/README.md) | [D1 BLUE](https://oom.lt/electronic_led_0603_blue) |
| [B11 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80ec79&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/sparkfun/README.md) / [spar_80ec79_b11](../../navigation/functional_block/indicator/status/sparkfun/spar_80ec79_b11/README.md) | D4 Incandescent (unmatched) |
| [B12 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80ec79&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/sparkfun/README.md) / [spar_80ec79_b12](../../navigation/functional_block/indicator/status/sparkfun/spar_80ec79_b12/README.md) | D2 White, 60mA (unmatched) |

### Memory blocks

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Flash](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80ec79&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [flash](../../navigation/functional_block/memory/flash/README.md) / [sparkfun](../../navigation/functional_block/memory/flash/sparkfun/README.md) / [spar_80ec79](../../navigation/functional_block/memory/flash/sparkfun/spar_80ec79/README.md) | U3 4MB Flash (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80ec79&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_80ec79](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_80ec79/README.md) | [C1 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B15 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80ec79&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_80ec79](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_80ec79/README.md) | [C2 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80ec79&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_80ec79](../../navigation/functional_block/test/contact/sparkfun/spar_80ec79/README.md) | J5 Flash Programming (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

16 blocks · 76 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
