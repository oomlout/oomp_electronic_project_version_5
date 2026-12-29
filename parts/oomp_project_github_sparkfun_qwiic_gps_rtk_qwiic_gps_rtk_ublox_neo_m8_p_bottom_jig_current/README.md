# Hardware/Jig/Qwiic GPS-RTK - ublox NEO-M8P-BottomJig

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

OOMP matched **14 of 17 eligible references (82.4%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 98 other references. The PCB contains 80 footprints. Assembly placement coverage is unavailable. The match total includes 6 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| H1, H3, JP31, JP41, JP91, JP101 | 6 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP15 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| MT_FAIL0, MT_PASS0, PT_FAIL0, PT_PASS0 | 4 | [`electronic_led_1206`](https://oom.lt/electronic_led_1206) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U2 | 1 | [`electronic_ic_logic_quad_bilateral_switch_soic_14_nexperia_74lvc4066d_112`](https://oom.lt/electronic_ic_logic_quad_bilateral_switch_soic_14_nexperia_74lvc4066d_112) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U1 | FLYING_JALAPENO | FLYING_JALAPENO_V3_M | No supported OOMP component family could be inferred. |
| U$47 | — | NUBBIN_LOCKER | Component family was inferred, but package size was not. |
| U$48 | — | NUBBIN_LOCKER | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Qwiic_GPS-RTK)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f6968) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_qwiic_gps_rtk_qwiic_gps_rtk_ublox_neo_m8_p_bottom_jig_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [test](../../navigation/board_pattern/test/README.md) / [fixture](../../navigation/board_pattern/test/fixture/README.md) / [example_0001](../board_pattern_test_fixture/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Qwiic GPS RTK ublox NEO M8 P Bottom Jig modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0202/README.md) · [SPI](../interface_digital_spi/example/example_0076/README.md) · [UART](../interface_digital_uart/example/example_0096/README.md) |

**Still to verify** · Confirm target identity and fixture connections. Schematic mentions NEO-M8P but PCB text says Spectral Triad SEN-15050.

[Switch](#circuit-1) | [Power and data header](#circuit-2) | [Data only header](#circuit-3) | [I²C header](#circuit-4) | [Test fixture](#circuit-5) | [Status](#circuit-6) | [Touch](#circuit-7)

<a name="circuit-1"></a>
### Switch · U2 · 74LVC4066

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Switch · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f6968&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [switch](../../navigation/functional_block/analog/switch/README.md) / [74lvc4066](../../navigation/functional_block/analog/switch/74lvc4066/README.md) / [example_0001](../functional_block_analog_switch_74lvc4066/example/example_0001/README.md) | [U2 74LVC4066](https://oom.lt/electronic_ic_logic_quad_bilateral_switch_soic_14_nexperia_74lvc4066d_112) · J_SCL0 JUMPER-SMT_2_NO_NO-SILK (unmatched) · J_SCL1 JUMPER-SMT_2_NO_NO-SILK (unmatched) · J_SCL2 JUMPER-SMT_2_NO_NO-SILK (unmatched) · J_SDA0 JUMPER-SMT_2_NO_NO-SILK (unmatched) |

<a name="circuit-2"></a>
### Power and data header · J1 · 7 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Power and data header · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f6968&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1609](../functional_block_connector_header/example/example_1609/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [J1 CONN_07NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |

<a name="circuit-3"></a>
### Data only header · JP15 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Data only header · JP15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f6968&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1610](../functional_block_connector_header/example/example_1610/README.md)<br>JP15 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP15 M06NO_SILK_FEMALE_PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-4"></a>
### I²C header · J3 · 4 pads · 2.54 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · I²C header · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f6968&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1611](../functional_block_connector_header/example/example_1611/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [J3 PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-5"></a>
### Test fixture · U1 · FLYING_JALAPENO

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Test fixture · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f6968&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [test_fixture](../../navigation/functional_block/connector/test_fixture/README.md) / [example_0001](../functional_block_connector_test_fixture/example/example_0001/README.md) | U1 FLYING_JALAPENO (unmatched) |

<a name="circuit-6"></a>
### Status · 4 × LED1206

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Status · MT_FAIL0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f6968&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0367](../functional_block_indicator_status/example/example_0367/README.md) | [MT_FAIL0 LED1206](https://oom.lt/electronic_led_1206) |
| [B7 · Status · MT_PASS0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f6968&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0368](../functional_block_indicator_status/example/example_0368/README.md) | [MT_PASS0 LED1206](https://oom.lt/electronic_led_1206) |
| [B8 · Status · PT_FAIL0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f6968&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0369](../functional_block_indicator_status/example/example_0369/README.md) | [PT_FAIL0 LED1206](https://oom.lt/electronic_led_1206) |
| [B9 · Status · PT_PASS0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f6968&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0370](../functional_block_indicator_status/example/example_0370/README.md) | [PT_PASS0 LED1206](https://oom.lt/electronic_led_1206) |

<a name="circuit-7"></a>
### Touch · BUTTON2 · CAPSENSE_BUTTON_PAD_ONLY

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Touch · BUTTON2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f6968&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [touch](../../navigation/functional_block/input/touch/README.md) / [example_0010](../functional_block_input_touch/example/example_0010/README.md) | BUTTON2 CAPSENSE_BUTTON_PAD_ONLY (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U2 switches SDA, SCL and cross-coupled UART lines. TARGET nets stop at U2 and jumpers. U1 RAW pads 4 and 34 have no original net. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

10 blocks · 108 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm target identity and fixture connections. Schematic mentions NEO-M8P but PCB text says Spectral Triad SEN-15050.
<!-- catalogue-blocks:end -->
