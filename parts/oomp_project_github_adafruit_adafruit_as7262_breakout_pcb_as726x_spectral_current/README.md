# AS726x-Spectral_REV-D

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

OOMP matched **17 of 22 eligible references (77.3%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 31 other references. The PCB contains 34 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3 | 3 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C5 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0805_green`](https://oom.lt/electronic_led_0805_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| EXT_LED0 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| FTDI1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q3 | 1 | [`electronic_transistor_sot_363_6_mosfet_n_channel_dual`](https://oom.lt/electronic_transistor_sot_363_6_mosfet_n_channel_dual) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8 | 1 | [`electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin`](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | awaiting render |
| U$2, U$3, U$22, U$23 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | L130-5780001400001 | EVERLIGHT_45-21 | Component family was inferred, but package size was not. |
| D3 | IN4148 | SOD-323 | Component family was inferred, but package size was not. |
| U1 | AT25SF041-SSHD-B | SOIC8_150MIL | No supported OOMP component family could be inferred. |
| U2 | AS7262-BLGT | AS726X_LGA20 | No supported OOMP component family could be inferred. |
| U3 | MIC5225-3.3 | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-AS7262-Breakout-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4dbc1) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_as7262_breakout_pcb_as726x_spectral_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor_breakout](../../navigation/board_pattern/sensor_breakout/README.md) / [i2c_uart](../../navigation/board_pattern/sensor_breakout/i2c_uart/README.md) / [adafruit](../../navigation/board_pattern/sensor_breakout/i2c_uart/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="AS726x Spectral modules">](oomp_normalized/presentation/module_square.svg)

[Level translation](#level-translation-blocks) | [Configuration](#configuration-blocks) | [Illumination](#illumination-blocks) | [Power supply](#power-supply-blocks) | [Sensor](#sensor-blocks) | [Analog](#analog-blocks) | [Connector](#connector-blocks) | [Indicator](#indicator-blocks) | [Memory](#memory-blocks) | [Test](#test-blocks)

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Bus translation](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4dbc1&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [dual_i2c](../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) / [adafruit](../../navigation/functional_block/level_translation/mosfet/dual_i2c/adafruit/README.md) / [adaf_f4dbc1](../../navigation/functional_block/level_translation/mosfet/dual_i2c/adafruit/adaf_f4dbc1/README.md) | [Q3 BSS138](https://oom.lt/electronic_transistor_sot_363_6_mosfet_n_channel_dual) · [R8 10k](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Serial mode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4dbc1&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [mode](../../navigation/functional_block/configuration/mode/README.md) / [adafruit](../../navigation/functional_block/configuration/mode/adafruit/README.md) / [adaf_f4dbc1](../../navigation/functional_block/configuration/mode/adafruit/adaf_f4dbc1/README.md) | UART0 SOLDERJUMPER (unmatched) · [R2 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

### Illumination blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Sensor lighting](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4dbc1&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [illumination](../../navigation/functional_block/illumination/README.md) / [led](../../navigation/functional_block/illumination/led/README.md) / [adafruit](../../navigation/functional_block/illumination/led/adafruit/README.md) / [adaf_f4dbc1](../../navigation/functional_block/illumination/led/adafruit/adaf_f4dbc1/README.md) | D1 L130-5780001400001 (unmatched) · LED0 SOLDERJUMPERCLOSED (unmatched) · [EXT_LED0 HEADER-1X2ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · MIC5225-3.3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4dbc1&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic522533](../../navigation/functional_block/power_supply/linear_regulator/mic522533/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/mic522533/adafruit/README.md) / [adaf_f4dbc1](../../navigation/functional_block/power_supply/linear_regulator/mic522533/adafruit/adaf_f4dbc1/README.md) | U3 MIC5225-3.3 (unmatched) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) (candidate) · [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B12 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4dbc1&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_f4dbc1](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_f4dbc1/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · AS7262-BLGT](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4dbc1&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [optical](../../navigation/functional_block/sensor/optical/README.md) / [as726x](../../navigation/functional_block/sensor/optical/as726x/README.md) / [adafruit](../../navigation/functional_block/sensor/optical/as726x/adafruit/README.md) / [adaf_f4dbc1](../../navigation/functional_block/sensor/optical/as726x/adafruit/adaf_f4dbc1/README.md) | U2 AS7262-BLGT (unmatched) · [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4dbc1&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [adafruit](../../navigation/functional_block/analog/diode/adafruit/README.md) / [adaf_f4dbc1](../../navigation/functional_block/analog/diode/adafruit/adaf_f4dbc1/README.md) | [D3 IN4148](https://oom.lt/electronic_diode_schottky_sod_323) (candidate) |
| [B7 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4dbc1&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_f4dbc1](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_f4dbc1/README.md) | [R7 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4dbc1&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_f4dbc1](../../navigation/functional_block/connector/header/adafruit/adaf_f4dbc1/README.md) | [FTDI1 HEADER-1X7ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |
| [B9 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4dbc1&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_f4dbc1_b9](../../navigation/functional_block/connector/header/adafruit/adaf_f4dbc1_b9/README.md) | [JP2 HEADER-1X7ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4dbc1&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [adafruit](../../navigation/functional_block/indicator/status/adafruit/README.md) / [adaf_f4dbc1](../../navigation/functional_block/indicator/status/adafruit/adaf_f4dbc1/README.md) | [D2 GREEN](https://oom.lt/electronic_led_0805_green) |

### Memory blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Flash](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4dbc1&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [flash](../../navigation/functional_block/memory/flash/README.md) / [adafruit](../../navigation/functional_block/memory/flash/adafruit/README.md) / [adaf_f4dbc1](../../navigation/functional_block/memory/flash/adafruit/adaf_f4dbc1/README.md) | U1 AT25SF041-SSHD-B (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4dbc1&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_f4dbc1](../../navigation/functional_block/test/contact/adafruit/adaf_f4dbc1/README.md) | TP1 PTR1TP15R (unmatched) |
| [B14 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4dbc1&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_f4dbc1_b14](../../navigation/functional_block/test/contact/adafruit/adaf_f4dbc1_b14/README.md) | TP2 PTR1TP15R (unmatched) |
| [B15 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4dbc1&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_f4dbc1_b15](../../navigation/functional_block/test/contact/adafruit/adaf_f4dbc1_b15/README.md) | TP3 PTR1TP15R (unmatched) |
| [B16 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4dbc1&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_f4dbc1_b16](../../navigation/functional_block/test/contact/adafruit/adaf_f4dbc1_b16/README.md) | TP4 PTR1TP15R (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

UART0 selects the shared RX/SCL and TX/SDA interface. Q3 translates both lines. U2 CSN_EE selects U1 flash. LED0 links D1 to LED_DRV.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

16 blocks · 91 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Check C1. Its 10uF value and 3.3V bypass placement conflict with the resistor symbol.
<!-- catalogue-blocks:end -->
