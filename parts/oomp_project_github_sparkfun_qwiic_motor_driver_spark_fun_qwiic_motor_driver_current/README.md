# Hardware/SparkFun_Qwiic_Motor_Driver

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

OOMP matched **19 of 25 eligible references (76.0%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 66 other references. The PCB contains 62 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C4, C6, C9 | 4 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C5, C7, C8 | 4 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H1, H2, H3, H4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_470_ohm`](https://oom.lt/electronic_resistor_0603_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3 | 2 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5 | 2 | [`electronic_resistor_0603_1_ohm`](https://oom.lt/electronic_resistor_0603_1_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | Power In | SCREWTERMINAL-3.5MM-2 | Component family was inferred, but package size was not. |
| J2 | Motor Connections | SCREWTERMINAL-3.5MM-4 | Component family was inferred, but package size was not. |
| J3 | Qwiic | JST04_1MM_RA | JST SH match requires a compatible mating direction, signal pads and mounting tabs. |
| J4 | Qwiic | JST04_1MM_RA | JST SH match requires a compatible mating direction, signal pads and mounting tabs. |
| U1 | DRV8835 | WSON-12 | No supported OOMP component family could be inferred. |
| U2 | CY8C4245LQI-483 | QFN-40 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Qwiic_Motor_Driver)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c90630) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_qwiic_motor_driver_spark_fun_qwiic_motor_driver_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [driver](../../navigation/board_pattern/driver/README.md) / [motor](../../navigation/board_pattern/driver/motor/README.md) / [sparkfun](../../navigation/board_pattern/driver/motor/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Spark Fun Qwiic Motor Driver modules">](oomp_normalized/presentation/module_square.svg)

[Connector](#connector-blocks) | [Communication](#communication-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Drive](#drive-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Programming](#programming-blocks) | [Test](#test-blocks)

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · I2C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c90630&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [sparkfun](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/README.md) / [spar_c90630](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/spar_c90630/README.md) | J3 Qwiic (unmatched) · J4 Qwiic (unmatched) |
| [B18 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c90630&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [sparkfun](../../navigation/functional_block/connector/terminal/sparkfun/README.md) / [spar_c90630](../../navigation/functional_block/connector/terminal/sparkfun/spar_c90630/README.md) | J2 Motor Connections (unmatched) |
| [B19 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c90630&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [sparkfun](../../navigation/functional_block/connector/terminal/sparkfun/README.md) / [spar_c90630_b19](../../navigation/functional_block/connector/terminal/sparkfun/spar_c90630_b19/README.md) | J1 Power In (unmatched) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c90630&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [sparkfun](../../navigation/functional_block/communication/i2c/pullups/sparkfun/README.md) / [spar_c90630](../../navigation/functional_block/communication/i2c/pullups/sparkfun/spar_c90630/README.md) | [R2 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R3 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · JP6 JUMPER-SMT_3_2-NC_TRACE_NO-SILK (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c90630&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_c90630](../../navigation/functional_block/indicator/activity/sparkfun/spar_c90630/README.md) | [D1 BLUE](https://oom.lt/electronic_led_0603_blue) · [R1 470](https://oom.lt/electronic_resistor_0603_470_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · CY8C4245LQI-483](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c90630&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [cy8c4245](../../navigation/functional_block/controller/microcontroller/cy8c4245/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/cy8c4245/sparkfun/README.md) / [spar_c90630](../../navigation/functional_block/controller/microcontroller/cy8c4245/sparkfun/spar_c90630/README.md) | U2 CY8C4245LQI-483 (unmatched) |

### Drive blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · DRV8835](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c90630&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [motor](../../navigation/functional_block/drive/motor/README.md) / [drv8835](../../navigation/functional_block/drive/motor/drv8835/README.md) / [sparkfun](../../navigation/functional_block/drive/motor/drv8835/sparkfun/README.md) / [spar_c90630](../../navigation/functional_block/drive/motor/drv8835/sparkfun/spar_c90630/README.md) | U1 DRV8835 (unmatched) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c90630&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_c0ff5d](../../navigation/functional_block/analog/capacitor/sparkfun/spar_c0ff5d/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B7 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c90630&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_c90630](../../navigation/functional_block/analog/capacitor/sparkfun/spar_c90630/README.md) | [C6 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B8 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c90630&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_c0ff5d_b10](../../navigation/functional_block/analog/capacitor/sparkfun/spar_c0ff5d_b10/README.md) | [C3 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B9 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c90630&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_c90630_b9](../../navigation/functional_block/analog/capacitor/sparkfun/spar_c90630_b9/README.md) | [C5 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B10 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c90630&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_c90630_b10](../../navigation/functional_block/analog/capacitor/sparkfun/spar_c90630_b10/README.md) | [C7 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B11 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c90630&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_c90630_b11](../../navigation/functional_block/analog/capacitor/sparkfun/spar_c90630_b11/README.md) | [C8 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B12 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c90630&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_45b3d3](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_45b3d3/README.md) | [R4 1](https://oom.lt/electronic_resistor_0603_1_ohm) |
| [B13 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c90630&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_c90630](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_c90630/README.md) | [R5 1](https://oom.lt/electronic_resistor_0603_1_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c90630&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_c90630](../../navigation/functional_block/configuration/strap/sparkfun/spar_c90630/README.md) | JP1 JUMPER-PAD-2 (unmatched) |
| [B15 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c90630&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_c90630_b15](../../navigation/functional_block/configuration/strap/sparkfun/spar_c90630_b15/README.md) | JP2 JUMPER-PAD-2 (unmatched) |
| [B16 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c90630&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_c90630_b16](../../navigation/functional_block/configuration/strap/sparkfun/spar_c90630_b16/README.md) | JP3 JUMPER-PAD-2 (unmatched) |
| [B17 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c90630&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_c90630_b17](../../navigation/functional_block/configuration/strap/sparkfun/spar_c90630_b17/README.md) | JP4 JUMPER-PAD-2 (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c90630&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [sparkfun](../../navigation/functional_block/programming/reset/sparkfun/README.md) / [spar_c0ff5d](../../navigation/functional_block/programming/reset/sparkfun/spar_c0ff5d/README.md) | [C9 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c90630&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_489b92_b31_revision_2](../../navigation/functional_block/test/contact/sparkfun/spar_489b92_b31_revision_2/README.md) | TP1 TEST-POINTTP_15TH_THRU (unmatched) |
| [B22 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c90630&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_c90630](../../navigation/functional_block/test/contact/sparkfun/spar_c90630/README.md) | TP2 TEST-POINTTP_15TH_THRU (unmatched) |
| [B23 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c90630&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_c90630_b23](../../navigation/functional_block/test/contact/sparkfun/spar_c90630_b23/README.md) | TP3 TEST-POINTTP_15TH_THRU (unmatched) |
| [B24 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c90630&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_c90630_b24](../../navigation/functional_block/test/contact/sparkfun/spar_c90630_b24/README.md) | TP4 TEST-POINTTP_15TH_THRU (unmatched) |
| [B25 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c90630&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_489b92_b38_revision_2](../../navigation/functional_block/test/contact/sparkfun/spar_489b92_b38_revision_2/README.md) | TP5 TEST-POINTTP_15TH_THRU (unmatched) |
| [B26 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c90630&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_489b92_b39_revision_2](../../navigation/functional_block/test/contact/sparkfun/spar_489b92_b39_revision_2/README.md) | TP6 TEST-POINTTP_15TH_THRU (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

VIN feeds the bridge and 3.3V reaches the controller via Qwiic. JP1 to JP4 select mode bits. JP6 controls the bus pull-ups. U2 drives DRV8835 MODE and both input pairs via P2.0 through P2.4.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

26 blocks · 115 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
