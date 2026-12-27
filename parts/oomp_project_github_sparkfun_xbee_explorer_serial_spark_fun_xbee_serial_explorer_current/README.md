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

OOMP matched **24 of 36 eligible references (66.7%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 37 other references. The PCB contains 51 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2, C3, C4, C5, C6, C8 | 6 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_1206_yellow`](https://oom.lt/electronic_led_1206_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3, D4 | 2 | [`electronic_led_1206_green`](https://oom.lt/electronic_led_1206_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D5 | 1 | [`electronic_led_1206_red`](https://oom.lt/electronic_led_1206_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_11_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R3, R4, R7, R11 | 5 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0603_390_ohm`](https://oom.lt/electronic_resistor_0603_390_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_240_ohm`](https://oom.lt/electronic_resistor_0603_240_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$5, U$9, U$10, U$11 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| C7 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| D1 | MBRA140 | SMA-DIODE | Component family was inferred, but package size was not. |
| F1 | PTCTHERMISTOR1206 | PTC-1206 | No supported OOMP component family could be inferred. |
| JP1 | RS232 | DB9 | No supported OOMP component family could be inferred. |
| JP4 | POWER_JACKPTH_LOCK | POWER_JACK_PTH_LOCK | No supported OOMP component family could be inferred. |
| Q1 | MBT2222 | SOT23-3 | Component family was inferred, but package size was not. |
| S1 | AYZ0202 | AYZ0202 | No supported OOMP component family could be inferred. |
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

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [radio](../../navigation/board_pattern/radio/README.md) / [rs232](../../navigation/board_pattern/radio/rs232/README.md) / [sparkfun](../../navigation/board_pattern/radio/rs232/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Spark Fun XBee Serial Explorer modules">](oomp_normalized/presentation/module_square.svg)

[Communication](#communication-blocks) | [Level translation](#level-translation-blocks) | [Power supply](#power-supply-blocks) | [Indicator](#indicator-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks) | [Protection](#protection-blocks) | [Test](#test-blocks)

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · RS232 interface](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [rs232](../../navigation/functional_block/communication/rs232/README.md) / [max232](../../navigation/functional_block/communication/rs232/max232/README.md) / [sparkfun](../../navigation/functional_block/communication/rs232/max232/sparkfun/README.md) / [spar_e73d07](../../navigation/functional_block/communication/rs232/max232/sparkfun/spar_e73d07/README.md) | U1 MAX232SOIC16 (unmatched) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C6 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B11 · Radio](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [sparkfun](../../navigation/functional_block/communication/radio/sparkfun/README.md) / [spar_e73d07](../../navigation/functional_block/communication/radio/sparkfun/spar_e73d07/README.md) | U2 XBEE-1B3 (unmatched) |

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · DTR inversion](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [transistor](../../navigation/functional_block/level_translation/transistor/README.md) / [sparkfun](../../navigation/functional_block/level_translation/transistor/sparkfun/README.md) / [spar_e73d07](../../navigation/functional_block/level_translation/transistor/sparkfun/spar_e73d07/README.md) | Q1 MBT2222 (unmatched) · [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R7 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Adjustable supply](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [adjustable](../../navigation/functional_block/power_supply/linear_regulator/adjustable/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/adjustable/sparkfun/README.md) / [spar_e73d07](../../navigation/functional_block/power_supply/linear_regulator/adjustable/sparkfun/spar_e73d07/README.md) | U3 LM117 (unmatched) · [R5 390](https://oom.lt/electronic_resistor_0603_390_ohm) · [R6 240](https://oom.lt/electronic_resistor_0603_240_ohm) |
| [B20 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_e73d07](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_e73d07/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B21 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_e73d07_b21](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_e73d07_b21/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt) (candidate) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_e73d07](../../navigation/functional_block/indicator/activity/sparkfun/spar_e73d07/README.md) | [D3 GREEN](https://oom.lt/electronic_led_1206_green) · [R3 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B5 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_e73d07_b5](../../navigation/functional_block/indicator/activity/sparkfun/spar_e73d07_b5/README.md) | [D4 GREEN](https://oom.lt/electronic_led_1206_green) · [R4 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B6 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_e73d07](../../navigation/functional_block/indicator/status/power/sparkfun/spar_e73d07/README.md) | [D5 RED](https://oom.lt/electronic_led_1206_red) · [R11 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B7 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_e73d07_b7](../../navigation/functional_block/indicator/activity/sparkfun/spar_e73d07_b7/README.md) | [D2 YELLOW](https://oom.lt/electronic_led_1206_yellow) · [R1 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_e73d07](../../navigation/functional_block/analog/capacitor/sparkfun/spar_e73d07/README.md) | [C8 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B9 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_e73d07_b9](../../navigation/functional_block/analog/capacitor/sparkfun/spar_e73d07_b9/README.md) | [C7 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt) (candidate) |
| [B10 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [sparkfun](../../navigation/functional_block/analog/diode/sparkfun/README.md) / [spar_e73d07](../../navigation/functional_block/analog/diode/sparkfun/spar_e73d07/README.md) | D1 MBRA140 (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_e73d07](../../navigation/functional_block/configuration/strap/sparkfun/spar_e73d07/README.md) | SJ1 JUMPER-PAD-3-2OF3_NC_BY_TRACE_SMALL (unmatched) |
| [B13 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_e73d07_b13](../../navigation/functional_block/configuration/strap/sparkfun/spar_e73d07_b13/README.md) | SJ2 JUMPER-PAD-3-2OF3_NC_BY_TRACE_SMALL (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B14 · De9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [de9](../../navigation/functional_block/connector/de9/README.md) / [sparkfun](../../navigation/functional_block/connector/de9/sparkfun/README.md) / [spar_e73d07](../../navigation/functional_block/connector/de9/sparkfun/spar_e73d07/README.md) | JP1 RS232 (unmatched) |
| [B15 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_e73d07](../../navigation/functional_block/connector/header/sparkfun/spar_e73d07/README.md) | [JP2 M11PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) |
| [B16 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_e73d07_b16](../../navigation/functional_block/connector/header/sparkfun/spar_e73d07_b16/README.md) | [JP3 M11PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) |
| [B17 · Power](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [sparkfun](../../navigation/functional_block/connector/power/sparkfun/README.md) / [spar_e73d07](../../navigation/functional_block/connector/power/sparkfun/spar_e73d07/README.md) | JP4 POWER_JACKPTH_LOCK (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_e73d07](../../navigation/functional_block/input/switch/sparkfun/spar_e73d07/README.md) | S1 AYZ0202 (unmatched) |
| [B19 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_e73d07_b19](../../navigation/functional_block/input/switch/sparkfun/spar_e73d07_b19/README.md) | S3 TAC_SWITCHSMD (unmatched) |

### Protection blocks

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Overcurrent](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [sparkfun](../../navigation/functional_block/protection/overcurrent/sparkfun/README.md) / [spar_e73d07](../../navigation/functional_block/protection/overcurrent/sparkfun/spar_e73d07/README.md) | F1 PTCTHERMISTOR1206 (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_e73d07](../../navigation/functional_block/test/contact/sparkfun/spar_e73d07/README.md) | TP1 TEST-POINTTP_15TH_THRU (unmatched) |
| [B24 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_e73d07_b24](../../navigation/functional_block/test/contact/sparkfun/spar_e73d07_b24/README.md) | TP2 TEST-POINTTP_15TH_THRU (unmatched) |
| [B25 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_e73d07_b25](../../navigation/functional_block/test/contact/sparkfun/spar_e73d07_b25/README.md) | TP3 TEST-POINTTP_15TH_THRU (unmatched) |
| [B26 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_e73d07_b26](../../navigation/functional_block/test/contact/sparkfun/spar_e73d07_b26/README.md) | TP4 TEST-POINTTP_15TH_THRU (unmatched) |
| [B27 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_e73d07_b27](../../navigation/functional_block/test/contact/sparkfun/spar_e73d07_b27/README.md) | TP5 TEST-POINTTP_15TH_THRU (unmatched) |
| [B28 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e73d07&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_e73d07_b28](../../navigation/functional_block/test/contact/sparkfun/spar_e73d07_b28/README.md) | TP6 TEST-POINTTP_15TH_THRU (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U2 DOUT feeds U1 T1IN. R1OUT returns to DIN. SJ1 and SJ2 select RS232 line order. Q1 inverts DTR.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

28 blocks · 143 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

U3 LM117 value conflicts with LM1117 symbol. Verify regulator variant and unassigned OUT pad 4.
<!-- catalogue-blocks:end -->
