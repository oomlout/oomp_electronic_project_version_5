# Hardware/DA16200_Thing_Plus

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

OOMP matched **30 of 44 eligible references (68.2%)**. Those matches cover 16 distinct catalogue entries. The matcher excluded 138 other references. The PCB contains 133 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3 | 3 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C7, C10 | 2 | [`electronic_capacitor_0402_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C8 | 1 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C9 | 1 | [`electronic_capacitor_0402_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_yellow`](https://oom.lt/electronic_led_0603_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D4 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H3, H4 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R4 | 2 | [`electronic_resistor_0402_5100_ohm`](https://oom.lt/electronic_resistor_0402_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R8 | 3 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R7 | 2 | [`electronic_resistor_0402_4700_ohm`](https://oom.lt/electronic_resistor_0402_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0402_2000_ohm`](https://oom.lt/electronic_resistor_0402_2000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R10, R17 | 2 | [`electronic_resistor_0402_2200_ohm`](https://oom.lt/electronic_resistor_0402_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R11, R12 | 2 | [`electronic_resistor_0402_27_ohm`](https://oom.lt/electronic_resistor_0402_27_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R13, R14, R15, R16, R20 | 5 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R18 | 1 | [`electronic_resistor_0402_100_ohm`](https://oom.lt/electronic_resistor_0402_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D2 | 1A/23V/620mV | SOD-323 | Component family was inferred, but package size was not. |
| D5 | PRTR5V0U2F | SOT886 | Component family was inferred, but package size was not. |
| J2 | THING_PLUS | THING_PLUS | No supported OOMP component family could be inferred. |
| J3 | Qwiic | JST04_1MM_RA | JST SH match requires a compatible mating direction, signal pads and mounting tabs. |
| J4 | JST_2MM_MALE | JST-2-SMD | No supported OOMP component family could be inferred. |
| J5 | USB C | USB-C-16P-4LAYER-ISOLATED | Component family was inferred, but package size was not. |
| J7 | CORTEX_JTAG_DEBUG_PTH_NS | 2X5-PTH-1.27MM-NO_SILK | No supported OOMP component family could be inferred. |
| Q1 | 20V/4.2A/52mΩ/1.4W | SOT23-3 | Component family was inferred, but package size was not. |
| S1 | SWITCH-SPDT-SMD-AYZ0202 | SWITCH_DPDT_SMD_AYZ0202 | No supported OOMP component family could be inferred. |
| S2 | MOMENTARY-SWITCH-SPST-SMD-5.2MM-TALL | TACTILE_SWITCH_SMD_5.2MM | No supported OOMP component family could be inferred. |
| U1 | DA16200MOD | XCVR_DA16200MOD-AAC4WA32 | No supported OOMP component family could be inferred. |
| U2 | CH340E_MSOP10 | MSOP10 | No supported OOMP component family could be inferred. |
| U3 | MCP73831 | SOT23-5 | No supported OOMP component family could be inferred. |
| U7 | XC6222B331MR-G | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun_Thing_Plus_DA16200)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_thing_plus_da16200_da16200_thing_plus_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [wireless](../../navigation/board_pattern/mcu_breakout/wireless/README.md) / [sparkfun](../../navigation/board_pattern/mcu_breakout/wireless/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="DA16200 Thing Plus modules">](oomp_normalized/presentation/module_square.svg)

[Connector](#connector-blocks) | [Communication](#communication-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Battery](#battery-blocks) | [Configuration](#configuration-blocks) | [Input](#input-blocks) | [Programming](#programming-blocks) | [Protection](#protection-blocks) | [Test](#test-blocks)

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · I2C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [sparkfun](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/README.md) / [spar_d1a3bf](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/spar_d1a3bf/README.md) | J3 Qwiic (unmatched) |
| [B35 · Debug contacts](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_d1a3bf](../../navigation/functional_block/connector/header/sparkfun/spar_d1a3bf/README.md) | J7 CORTEX_JTAG_DEBUG_PTH_NS (unmatched) |
| [B36 · Thing plus](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [thing_plus](../../navigation/functional_block/connector/header/thing_plus/README.md) / [sparkfun](../../navigation/functional_block/connector/header/thing_plus/sparkfun/README.md) / [spar_d1a3bf](../../navigation/functional_block/connector/header/thing_plus/sparkfun/spar_d1a3bf/README.md) | J2 THING_PLUS (unmatched) |
| [B37 · Jst](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [sparkfun](../../navigation/functional_block/connector/jst/sparkfun/README.md) / [spar_a8c1f3](../../navigation/functional_block/connector/jst/sparkfun/spar_a8c1f3/README.md) | J4 JST_2MM_MALE (unmatched) |
| [B38 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [sparkfun](../../navigation/functional_block/connector/usb/sparkfun/README.md) / [spar_d1a3bf](../../navigation/functional_block/connector/usb/sparkfun/spar_d1a3bf/README.md) | [J5 USB C](https://oom.lt/electronic_connector_usb_c_surface_mount_16_pin) (candidate) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [sparkfun](../../navigation/functional_block/communication/i2c/pullups/sparkfun/README.md) / [spar_d1a3bf](../../navigation/functional_block/communication/i2c/pullups/sparkfun/spar_d1a3bf/README.md) | [R10 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) · [R17 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) · I2C_PU0 JUMPER-SMT_3_2-NC_TRACE_SILK (unmatched) |
| [B28 · Ch340](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [ch340](../../navigation/functional_block/communication/usb_uart/ch340/README.md) / [sparkfun](../../navigation/functional_block/communication/usb_uart/ch340/sparkfun/README.md) / [spar_d1a3bf](../../navigation/functional_block/communication/usb_uart/ch340/sparkfun/spar_d1a3bf/README.md) | U2 CH340E_MSOP10 (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_d1a3bf](../../navigation/functional_block/indicator/activity/sparkfun/spar_d1a3bf/README.md) | [D4 BLUE](https://oom.lt/electronic_led_0603_blue) · [R3 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) |
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_1e04fb](../../navigation/functional_block/indicator/status/power/sparkfun/spar_1e04fb/README.md) | [D3 RED](https://oom.lt/electronic_led_0603_red) · [R8 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) · LED0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |
| [B5 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_d1a3bf_b5](../../navigation/functional_block/indicator/activity/sparkfun/spar_d1a3bf_b5/README.md) | [D1 Yellow](https://oom.lt/electronic_led_0603_yellow) · [R2 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) · CHG_LED0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · DA16200MOD](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [module](../../navigation/functional_block/controller/module/README.md) / [da16200](../../navigation/functional_block/controller/module/da16200/README.md) / [sparkfun](../../navigation/functional_block/controller/module/da16200/sparkfun/README.md) / [spar_d1a3bf](../../navigation/functional_block/controller/module/da16200/sparkfun/spar_d1a3bf/README.md) | U1 DA16200MOD (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · XC6222B331MR-G](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [xc6222](../../navigation/functional_block/power_supply/linear_regulator/xc6222/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/xc6222/sparkfun/README.md) / [spar_d1a3bf](../../navigation/functional_block/power_supply/linear_regulator/xc6222/sparkfun/spar_d1a3bf/README.md) | U7 XC6222B331MR-G (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C9 2.2uF](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_d1a3bf](../../navigation/functional_block/analog/capacitor/sparkfun/spar_d1a3bf/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B9 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_d1a3bf](../../navigation/functional_block/analog/capacitor/sparkfun/spar_d1a3bf/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B10 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_d1a3bf_b10](../../navigation/functional_block/analog/capacitor/sparkfun/spar_d1a3bf_b10/README.md) | [C8 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B11 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_16a614_b10](../../navigation/functional_block/analog/capacitor/sparkfun/spar_16a614_b10/README.md) | [C10 4.7uF](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) |
| [B12 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_16a614_b9](../../navigation/functional_block/analog/capacitor/sparkfun/spar_16a614_b9/README.md) | [C7 4.7uF](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) |
| [B13 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [sparkfun](../../navigation/functional_block/analog/diode/sparkfun/README.md) / [spar_d1a3bf](../../navigation/functional_block/analog/diode/sparkfun/spar_d1a3bf/README.md) | [D2 1A/23V/620mV](https://oom.lt/electronic_diode_schottky_sod_323) (candidate) |
| [B14 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_d1a3bf](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_d1a3bf/README.md) | [R14 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B15 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_16a614_b18](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_16a614_b18/README.md) | [R15 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B16 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_d1a3bf_b16](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_d1a3bf_b16/README.md) | [R20 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B17 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_d1a3bf_b17](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_d1a3bf_b17/README.md) | [R6 2.0K](https://oom.lt/electronic_resistor_0402_2000_ohm) |
| [B18 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_d1a3bf_b18](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_d1a3bf_b18/README.md) | [R5 4.7k](https://oom.lt/electronic_resistor_0402_4700_ohm) |
| [B19 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_d1a3bf_b19](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_d1a3bf_b19/README.md) | [R7 4.7k](https://oom.lt/electronic_resistor_0402_4700_ohm) |
| [B20 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_d1a3bf_b20](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_d1a3bf_b20/README.md) | [R1 5.1k](https://oom.lt/electronic_resistor_0402_5100_ohm) |
| [B21 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_d1a3bf_b21](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_d1a3bf_b21/README.md) | [R4 5.1k](https://oom.lt/electronic_resistor_0402_5100_ohm) |
| [B22 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_d1a3bf](../../navigation/functional_block/analog/resistor/sparkfun/spar_d1a3bf/README.md) | [R18 100](https://oom.lt/electronic_resistor_0402_100_ohm) |
| [B23 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_d1a3bf_b23](../../navigation/functional_block/analog/resistor/sparkfun/spar_d1a3bf_b23/README.md) | [R16 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B24 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_d1a3bf_b24](../../navigation/functional_block/analog/resistor/sparkfun/spar_d1a3bf_b24/README.md) | [R11 27](https://oom.lt/electronic_resistor_0402_27_ohm) |
| [B25 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_d1a3bf_b25](../../navigation/functional_block/analog/resistor/sparkfun/spar_d1a3bf_b25/README.md) | [R12 27](https://oom.lt/electronic_resistor_0402_27_ohm) |
| [B26 · Transistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [sparkfun](../../navigation/functional_block/analog/transistor/sparkfun/README.md) / [spar_d1a3bf](../../navigation/functional_block/analog/transistor/sparkfun/spar_d1a3bf/README.md) | Q1 20V/4.2A/52mΩ/1.4W (unmatched) |

### Battery blocks

| Circuit and taxonomy | Components |
|---|---|
| [B27 · Charger](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [sparkfun](../../navigation/functional_block/battery/charger/sparkfun/README.md) / [spar_d1a3bf](../../navigation/functional_block/battery/charger/sparkfun/spar_d1a3bf/README.md) | U3 MCP73831 (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B29 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_d1a3bf](../../navigation/functional_block/configuration/strap/sparkfun/spar_d1a3bf/README.md) | MEAS0 JUMPER-COMBO_2_NC_TRACE (unmatched) |
| [B30 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_d1a3bf_b30](../../navigation/functional_block/configuration/strap/sparkfun/spar_d1a3bf_b30/README.md) | CH_PWR0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |
| [B31 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_d1a3bf_b31](../../navigation/functional_block/configuration/strap/sparkfun/spar_d1a3bf_b31/README.md) | DA_MEAS0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |
| [B32 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_d1a3bf_b32](../../navigation/functional_block/configuration/strap/sparkfun/spar_d1a3bf_b32/README.md) | RST0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |
| [B33 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_d1a3bf_b33](../../navigation/functional_block/configuration/strap/sparkfun/spar_d1a3bf_b33/README.md) | SHLD0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |
| [B34 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_d1a3bf_b34](../../navigation/functional_block/configuration/strap/sparkfun/spar_d1a3bf_b34/README.md) | CHG0 JUMPER-SMT_3_1-NC_TRACE_SILK (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B39 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_d1a3bf](../../navigation/functional_block/input/switch/sparkfun/spar_d1a3bf/README.md) | S2 MOMENTARY-SWITCH-SPST-SMD-5.2MM-TALL (unmatched) |
| [B40 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_d1a3bf_b40](../../navigation/functional_block/input/switch/sparkfun/spar_d1a3bf_b40/README.md) | S1 SWITCH-SPDT-SMD-AYZ0202 (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B41 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B41)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [sparkfun](../../navigation/functional_block/programming/reset_bias/sparkfun/README.md) / [spar_d1a3bf](../../navigation/functional_block/programming/reset_bias/sparkfun/spar_d1a3bf/README.md) | [R13 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |

### Protection blocks

| Circuit and taxonomy | Components |
|---|---|
| [B42 · Transient suppression](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B42)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [transient_suppression](../../navigation/functional_block/protection/transient_suppression/README.md) / [sparkfun](../../navigation/functional_block/protection/transient_suppression/sparkfun/README.md) / [spar_d1a3bf](../../navigation/functional_block/protection/transient_suppression/sparkfun/spar_d1a3bf/README.md) | D5 PRTR5V0U2F (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B43 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B43)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_d1a3bf](../../navigation/functional_block/test/contact/sparkfun/spar_d1a3bf/README.md) | GPIOC7 TEST-POINT3 (unmatched) |
| [B44 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B44)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_d1a3bf_b44](../../navigation/functional_block/test/contact/sparkfun/spar_d1a3bf_b44/README.md) | TMS0 TEST-POINT3 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J7 debug labels share GPIO on U1. Confirm the pin multiplexing. J2 carries wake, power key and a shared reset and SPI clock label.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

44 blocks · 218 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J7](oomp_normalized/presentation/functional_blocks.html#B35) | Debug contacts | TCLK and TMS are named. TDI, TDO and reset positions land on GPIOC8, GPIOC7 and GPIOC6. Check their functions. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B36) | Thing Plus | I²C, U1RXI and U1TXO, A_CH2 and A_CH3 and SPI PICO, POCI and CSB. Check RESET/SPI_CLK. A0 to A3 are open. |
<!-- catalogue-blocks:end -->
