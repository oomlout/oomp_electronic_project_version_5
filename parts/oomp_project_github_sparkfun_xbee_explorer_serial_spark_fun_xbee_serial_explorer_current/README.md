# Hardware/SparkFun_XBee_Serial_Explorer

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

OOMP matched **28 of 36 eligible references (77.8%)**. Those matches cover 13 distinct catalogue entries. The matcher excluded 37 other references. The PCB contains 51 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C7 | 2 | [`electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj`](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| C2, C3, C4, C5, C6, C8 | 6 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_diode_schottky_sma_onsemi_mbra140t3g`](https://oom.lt/electronic_diode_schottky_sma_onsemi_mbra140t3g) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| D2 | 1 | [`electronic_led_1206_yellow`](https://oom.lt/electronic_led_1206_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3, D4 | 2 | [`electronic_led_1206_green`](https://oom.lt/electronic_led_1206_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D5 | 1 | [`electronic_led_1206_red`](https://oom.lt/electronic_led_1206_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_11_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R3, R4, R7, R11 | 5 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0603_390_ohm`](https://oom.lt/electronic_resistor_0603_390_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_240_ohm`](https://oom.lt/electronic_resistor_0603_240_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| S1 | 1 | [`electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl`](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl) | AYZ0202 contact map consistent, nominal geometry. Representative family only. | awaiting render |
| U$5, U$9, U$10, U$11 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| F1 | PTCTHERMISTOR1206 | PTC-1206 | No supported OOMP component family could be inferred. |
| JP1 | RS232 | DB9 | No supported OOMP component family could be inferred. |
| JP4 | POWER_JACKPTH_LOCK | POWER_JACK_PTH_LOCK | No supported OOMP component family could be inferred. |
| Q1 | MBT2222 | SOT23-3 | Component family was inferred, but package size was not. |
| S3 | TAC_SWITCHSMD | TACTILE-SWITCH-SMD | No supported OOMP component family could be inferred. |
| U1 | MAX232SOIC16 | SO016 | No supported OOMP component family could be inferred. |
| U2 | XBEE-1B3 | XBEE-SMD | No supported OOMP component family could be inferred. |
| U3 | LM117 | SOT223 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/XBee_Explorer_Serial)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_xbee_explorer_serial_spark_fun_xbee_serial_explorer_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [radio](../../navigation/board_pattern/radio/README.md) / [xbee](../../navigation/board_pattern/radio/xbee/README.md) / [example_0009](../board_pattern_radio_xbee/example/example_0009/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun XBee Serial Explorer modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0754/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0835/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0744/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0298/README.md) |

**Still to verify** · U3 LM117 value conflicts with LM1117 symbol. Verify regulator variant and unassigned OUT pad 4.

[Rs232](#circuit-1) | [Transistor](#circuit-2) | [Linear regulator](#circuit-3) | [Activity](#circuit-4) | [Indicator](#circuit-5) | [Capacitor](#circuit-6) | [Diode](#circuit-7) | [Radio](#circuit-8) | [Strap](#circuit-9) | [De9](#circuit-10) | [GPIO header](#circuit-11) | [Power](#circuit-12) | [Switch](#circuit-13) | [3.3V rail bypass](#circuit-14) | [Overcurrent](#circuit-15) | [Test contacts](#circuit-16)

<a name="circuit-1"></a>
### Rs232 · U1 · MAX232SOIC16

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Rs232 · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [rs232](../../navigation/functional_block/communication/rs232/README.md) / [max232](../../navigation/functional_block/communication/rs232/max232/README.md) / [example_0001](../functional_block_communication_rs232_max232/example/example_0001/README.md) | U1 MAX232SOIC16 (unmatched) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C6 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-2"></a>
### Transistor · Q1 · MBT2222

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Transistor · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [transistor](../../navigation/functional_block/level_translation/transistor/README.md) / [example_0002](../functional_block_level_translation_transistor/example/example_0002/README.md) | Q1 MBT2222 (unmatched) · [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R7 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-3"></a>
### Linear regulator · U3 · LM117

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Linear regulator · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [adjustable](../../navigation/functional_block/power_supply/linear_regulator/adjustable/README.md) / [example_0006](../functional_block_power_supply_linear_regulator_adjustable/example/example_0006/README.md) | U3 LM117 (unmatched) · [R5 390](https://oom.lt/electronic_resistor_0603_390_ohm) · [R6 240](https://oom.lt/electronic_resistor_0603_240_ohm) |

<a name="circuit-4"></a>
### Activity · 2 × GREEN · YELLOW

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Activity · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0915](../functional_block_indicator_activity/example/example_0915/README.md) | [D3 GREEN](https://oom.lt/electronic_led_1206_green) · [R3 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B5 · Activity · D4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0916](../functional_block_indicator_activity/example/example_0916/README.md) | [D4 GREEN](https://oom.lt/electronic_led_1206_green) · [R4 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B7 · Activity · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0917](../functional_block_indicator_activity/example/example_0917/README.md) | [D2 YELLOW](https://oom.lt/electronic_led_1206_yellow) · [R1 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-5"></a>
### Indicator · D5 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Indicator · D5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0344](../functional_block_indicator_status_power/example/example_0344/README.md) | [D5 RED](https://oom.lt/electronic_led_1206_red) · [R11 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-6"></a>
### Capacitor · 0.1uF · 10uF

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Capacitor · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1703](../functional_block_analog_capacitor/example/example_1703/README.md) | [C8 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B9 · Capacitor · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1704](../functional_block_analog_capacitor/example/example_1704/README.md) | [C7 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj) |

<a name="circuit-7"></a>
### Diode · D1 · MBRA140

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Diode · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0587](../functional_block_analog_diode/example/example_0587/README.md) | [D1 MBRA140](https://oom.lt/electronic_diode_schottky_sma_onsemi_mbra140t3g) |

<a name="circuit-8"></a>
### Radio · U2 · XBEE-1B3

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Radio · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [example_0026](../functional_block_communication_radio/example/example_0026/README.md) | U2 XBEE-1B3 (unmatched) |

<a name="circuit-9"></a>
### Strap · 2 × JUMPER-PAD-3-2OF3_NC_BY_TRACE_SMALL

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Strap · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_1040](../functional_block_configuration_strap/example/example_1040/README.md) | SJ1 JUMPER-PAD-3-2OF3_NC_BY_TRACE_SMALL (unmatched) |
| [B13 · Strap · SJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_1041](../functional_block_configuration_strap/example/example_1041/README.md) | SJ2 JUMPER-PAD-3-2OF3_NC_BY_TRACE_SMALL (unmatched) |

<a name="circuit-10"></a>
### De9 · JP1 · RS232

| Circuit and taxonomy | Components |
|---|---|
| [B14 · De9 · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [de9](../../navigation/functional_block/connector/de9/README.md) / [example_0002](../functional_block_connector_de9/example/example_0002/README.md) | JP1 RS232 (unmatched) |

<a name="circuit-11"></a>
### GPIO header · 2 × 11 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B15 · GPIO header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2835](../functional_block_connector_header/example/example_2835/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP2 M11PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) |
| [B16 · GPIO header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2836](../functional_block_connector_header/example/example_2836/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP3 M11PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) |

<a name="circuit-12"></a>
### Power · JP4 · POWER_JACKPTH_LOCK

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Power · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [example_0033](../functional_block_connector_power/example/example_0033/README.md) | JP4 POWER_JACKPTH_LOCK (unmatched) |

<a name="circuit-13"></a>
### Switch · AYZ0202 · TAC_SWITCHSMD

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Switch · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0706](../functional_block_input_switch/example/example_0706/README.md) | [S1 AYZ0202](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl) |
| [B19 · Switch · S3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0707](../functional_block_input_switch/example/example_0707/README.md) | S3 TAC_SWITCHSMD (unmatched) |

<a name="circuit-14"></a>
### 3.3V rail bypass · 0.1uF · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B20 · 3.3V rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1381](../functional_block_power_supply_bypass/example/example_1381/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B21 · 3.3V rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1382](../functional_block_power_supply_bypass/example/example_1382/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj) |

<a name="circuit-15"></a>
### Overcurrent · F1 · PTCTHERMISTOR1206

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Overcurrent · F1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [example_0080](../functional_block_protection_overcurrent/example/example_0080/README.md) | F1 PTCTHERMISTOR1206 (unmatched) |

<a name="circuit-16"></a>
### Test contacts · 6 × TEST-POINTTP_15TH_THRU

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1121](../functional_block_test_contact/example/example_1121/README.md) | TP1 TEST-POINTTP_15TH_THRU (unmatched) |
| [B24 · Test contacts · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1122](../functional_block_test_contact/example/example_1122/README.md) | TP2 TEST-POINTTP_15TH_THRU (unmatched) |
| [B25 · Test contacts · TP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1123](../functional_block_test_contact/example/example_1123/README.md) | TP3 TEST-POINTTP_15TH_THRU (unmatched) |
| [B26 · Test contacts · TP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1124](../functional_block_test_contact/example/example_1124/README.md) | TP4 TEST-POINTTP_15TH_THRU (unmatched) |
| [B27 · Test contacts · TP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1125](../functional_block_test_contact/example/example_1125/README.md) | TP5 TEST-POINTTP_15TH_THRU (unmatched) |
| [B28 · Test contacts · TP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1126](../functional_block_test_contact/example/example_1126/README.md) | TP6 TEST-POINTTP_15TH_THRU (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U2 DOUT feeds U1 T1IN. R1OUT returns to DIN. SJ1 and SJ2 select RS232 line order. Q1 inverts DTR.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

28 blocks · 143 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

U3 LM117 value conflicts with LM1117 symbol. Verify regulator variant and unassigned OUT pad 4.
<!-- catalogue-blocks:end -->
