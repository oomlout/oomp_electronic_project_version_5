# Hardware/Jig/SHTC3 Breakout-BottomJig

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

OOMP matched **21 of 26 eligible references (80.8%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 50 other references. The PCB contains 58 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| H1, H2, H3, H4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| MT_FAIL0, MT_PASS0, PROGRAM0, PT_FAIL0, PT_PASS0, S0, S1, S2, S3, S4 | 10 | [`electronic_led_1206`](https://oom.lt/electronic_led_1206) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R4, R5, R6 | 6 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BUTTON1 | CAPSENSE_BUTTON_PAD_ONLY | CAPSENSE_BUTTON_PADS_ONLY | No supported OOMP component family could be inferred. |
| BUTTON2 | CAPSENSE_BUTTON_PAD_ONLY | CAPSENSE_BUTTON_PADS_ONLY | No supported OOMP component family could be inferred. |
| U1 | FLYING_JALAPENO | FLYING_JALAPENO_V3_M | No supported OOMP component family could be inferred. |
| U2 | 74LVC4066 | SO14 | No supported OOMP component family could be inferred. |
| U3 | 74LVC4066 | SO14 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun_Humidity_Sensor_SHTC3)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fc42ea) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_humidity_sensor_shtc3_shtc3_breakout_bottom_jig_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [test](../../navigation/board_pattern/test/README.md) / [fixture](../../navigation/board_pattern/test/fixture/README.md) / [sparkfun](../../navigation/board_pattern/test/fixture/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="SHTC3 Breakout Bottom Jig modules">](oomp_normalized/presentation/module_square.svg)

[Analog](#analog-blocks) | [Indicator](#indicator-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks)

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · I²C and serial](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fc42ea&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [switch](../../navigation/functional_block/analog/switch/README.md) / [74lvc4066](../../navigation/functional_block/analog/switch/74lvc4066/README.md) / [sparkfun](../../navigation/functional_block/analog/switch/74lvc4066/sparkfun/README.md) / [spar_fc42ea_b1](../../navigation/functional_block/analog/switch/74lvc4066/sparkfun/spar_fc42ea_b1/README.md) | U2 74LVC4066 (unmatched) · J_SCL0 JUMPER-SMT_2_NO_NO-SILK (unmatched) · J_SCL2 JUMPER-SMT_2_NO_NO-SILK (unmatched) · J_SCL1 JUMPER-SMT_2_NO_NO-SILK (unmatched) · J_SDA0 JUMPER-SMT_2_NO_NO-SILK (unmatched) |
| [B2 · SPI switching](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fc42ea&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [switch](../../navigation/functional_block/analog/switch/README.md) / [74lvc4066](../../navigation/functional_block/analog/switch/74lvc4066/README.md) / [sparkfun](../../navigation/functional_block/analog/switch/74lvc4066/sparkfun/README.md) / [spar_fc42ea_b2_revision_2](../../navigation/functional_block/analog/switch/74lvc4066/sparkfun/spar_fc42ea_b2_revision_2/README.md) | U3 74LVC4066 (unmatched) · J_SCL5 JUMPER-SMT_2_NO_NO-SILK (unmatched) · J_SCL3 JUMPER-SMT_2_NO_NO-SILK (unmatched) · J_SCL4 JUMPER-SMT_2_NO_NO-SILK (unmatched) · J_SDA1 JUMPER-SMT_2_NO_NO-SILK (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fc42ea&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_fc42ea_b3](../../navigation/functional_block/indicator/activity/sparkfun/spar_fc42ea_b3/README.md) | [PROGRAM0 LED1206](https://oom.lt/electronic_led_1206) · [R1 330](https://oom.lt/electronic_resistor_0603_330_ohm) |
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fc42ea&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_fc42ea_b4_revision_2](../../navigation/functional_block/indicator/activity/sparkfun/spar_fc42ea_b4_revision_2/README.md) | [S0 LED1206](https://oom.lt/electronic_led_1206) · [R2 330](https://oom.lt/electronic_resistor_0603_330_ohm) |
| [B5 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fc42ea&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_fc42ea_b5_revision_2](../../navigation/functional_block/indicator/activity/sparkfun/spar_fc42ea_b5_revision_2/README.md) | [S1 LED1206](https://oom.lt/electronic_led_1206) · [R3 330](https://oom.lt/electronic_resistor_0603_330_ohm) |
| [B6 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fc42ea&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_fc42ea_b6_revision_2](../../navigation/functional_block/indicator/activity/sparkfun/spar_fc42ea_b6_revision_2/README.md) | [S2 LED1206](https://oom.lt/electronic_led_1206) · [R4 330](https://oom.lt/electronic_resistor_0603_330_ohm) |
| [B7 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fc42ea&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_fc42ea_b7_revision_2](../../navigation/functional_block/indicator/activity/sparkfun/spar_fc42ea_b7_revision_2/README.md) | [S3 LED1206](https://oom.lt/electronic_led_1206) · [R5 330](https://oom.lt/electronic_resistor_0603_330_ohm) |
| [B8 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fc42ea&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_fc42ea_b8_revision_2](../../navigation/functional_block/indicator/activity/sparkfun/spar_fc42ea_b8_revision_2/README.md) | [S4 LED1206](https://oom.lt/electronic_led_1206) · [R6 330](https://oom.lt/electronic_resistor_0603_330_ohm) |
| [B11 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fc42ea&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/sparkfun/README.md) / [spar_fc42ea_b11](../../navigation/functional_block/indicator/status/sparkfun/spar_fc42ea_b11/README.md) | [MT_FAIL0 LED1206](https://oom.lt/electronic_led_1206) |
| [B12 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fc42ea&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/sparkfun/README.md) / [spar_fc42ea_b12_revision_2](../../navigation/functional_block/indicator/status/sparkfun/spar_fc42ea_b12_revision_2/README.md) | [MT_PASS0 LED1206](https://oom.lt/electronic_led_1206) |
| [B13 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fc42ea&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/sparkfun/README.md) / [spar_fc42ea_b13_revision_2](../../navigation/functional_block/indicator/status/sparkfun/spar_fc42ea_b13_revision_2/README.md) | [PT_FAIL0 LED1206](https://oom.lt/electronic_led_1206) |
| [B14 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fc42ea&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/sparkfun/README.md) / [spar_fc42ea_b14_revision_2](../../navigation/functional_block/indicator/status/sparkfun/spar_fc42ea_b14_revision_2/README.md) | [PT_PASS0 LED1206](https://oom.lt/electronic_led_1206) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Isolated fixture pads](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fc42ea&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_fc42ea_b9](../../navigation/functional_block/connector/header/sparkfun/spar_fc42ea_b9/README.md) | [J3 PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B10 · Test fixture](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fc42ea&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [test_fixture](../../navigation/functional_block/connector/test_fixture/README.md) / [sparkfun](../../navigation/functional_block/connector/test_fixture/sparkfun/README.md) / [spar_fc42ea_b10](../../navigation/functional_block/connector/test_fixture/sparkfun/spar_fc42ea_b10/README.md) | U1 FLYING_JALAPENO (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Touch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fc42ea&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [touch](../../navigation/functional_block/input/touch/README.md) / [sparkfun](../../navigation/functional_block/input/touch/sparkfun/README.md) / [spar_fc42ea_b15](../../navigation/functional_block/input/touch/sparkfun/spar_fc42ea_b15/README.md) | BUTTON1 CAPSENSE_BUTTON_PAD_ONLY (unmatched) |
| [B16 · Touch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fc42ea&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [touch](../../navigation/functional_block/input/touch/README.md) / [sparkfun](../../navigation/functional_block/input/touch/sparkfun/README.md) / [spar_fc42ea_b16_revision_2](../../navigation/functional_block/input/touch/sparkfun/spar_fc42ea_b16_revision_2/README.md) | BUTTON2 CAPSENSE_BUTTON_PAD_ONLY (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Flying Jalapeno fixture, no fitted sensor inferred. RAW maps to pads 4 and 34 without contacts. U3 SPI enable lacks an external peer. J3 clock, data and 3.3V are singletons. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

16 blocks · 142 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle board has 67 layer 19 airwires and 40 multiple-contact groups but no traces, vias or zones. Recover routed fixture CAD and verify switch and probe connections.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J3](oomp_normalized/presentation/functional_blocks.html#B9) | Isolated fixture pads | Only GND is shared. SCL, SDA and 3.3V are separate from TARGET_SCL, TARGET_SDA and 3.3V_POWER. |
<!-- catalogue-blocks:end -->
