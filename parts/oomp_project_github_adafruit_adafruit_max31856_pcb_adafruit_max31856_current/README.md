# Adafruit MAX31856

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

OOMP matched **19 of 21 eligible references (90.5%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 27 other references. The PCB contains 28 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3 | 2 | [`electronic_capacitor_0805_10_nano_farad`](https://oom.lt/electronic_capacitor_0805_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C4, C5 | 3 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6, C7 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1, D2, D3 | 3 | [`electronic_diode_switching_sod_323_onsemi_1n4148ws`](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_9_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0805_100_ohm`](https://oom.lt/electronic_resistor_0805_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4, R5 | 3 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U2 | 1 | [`electronic_ic_converter_thermocouple_to_digital_converter_tssop_14_maxim_max31856`](https://oom.lt/electronic_ic_converter_thermocouple_to_digital_converter_tssop_14_maxim_max31856) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$13, U$14 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U1 | mic5225-3.3 | SOT23-5 | No supported OOMP component family could be inferred. |
| X1 | 3.5mm term | TERMBLOCK_1X2-3.5MM | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-MAX31856-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=90b439) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_max31856_pcb_adafruit_max31856_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor_breakout](../../navigation/board_pattern/sensor_breakout/README.md) / [spi](../../navigation/board_pattern/sensor_breakout/spi/README.md) / [adafruit](../../navigation/board_pattern/sensor_breakout/spi/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit MAX31856 modules">](oomp_normalized/presentation/module_square.svg)

[Sensor](#sensor-blocks) | [Analog](#analog-blocks) | [Level translation](#level-translation-blocks) | [Power supply](#power-supply-blocks) | [Connector](#connector-blocks)

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Thermocouple converter](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=90b439&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [thermocouple](../../navigation/functional_block/sensor/thermocouple/README.md) / [max31856](../../navigation/functional_block/sensor/thermocouple/max31856/README.md) / [adafruit](../../navigation/functional_block/sensor/thermocouple/max31856/adafruit/README.md) / [adaf_90b439](../../navigation/functional_block/sensor/thermocouple/max31856/adafruit/adaf_90b439/README.md) | [U2 MAX31856](https://oom.lt/electronic_ic_converter_thermocouple_to_digital_converter_tssop_14_maxim_max31856) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) · [C5 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Thermocouple filter](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=90b439&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rc_filter](../../navigation/functional_block/analog/rc_filter/README.md) / [differential](../../navigation/functional_block/analog/rc_filter/differential/README.md) / [adafruit](../../navigation/functional_block/analog/rc_filter/differential/adafruit/README.md) / [adaf_90b439](../../navigation/functional_block/analog/rc_filter/differential/adafruit/adaf_90b439/README.md) | [R1 100](https://oom.lt/electronic_resistor_0805_100_ohm) · [R2 100](https://oom.lt/electronic_resistor_0805_100_ohm) · [C1 0.01uF](https://oom.lt/electronic_capacitor_0805_10_nano_farad) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) · [C3 0.01uF](https://oom.lt/electronic_capacitor_0805_10_nano_farad) |

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · SPI input networks](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=90b439&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [diode](../../navigation/functional_block/level_translation/diode/README.md) / [adafruit](../../navigation/functional_block/level_translation/diode/adafruit/README.md) / [adaf_90b439](../../navigation/functional_block/level_translation/diode/adafruit/adaf_90b439/README.md) | [D1 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) · [R5 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) · [D2 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) · [R4 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) · [D3 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) · [R3 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · mic5225-3.3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=90b439&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic522533](../../navigation/functional_block/power_supply/linear_regulator/mic522533/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/mic522533/adafruit/README.md) / [adaf_90b439](../../navigation/functional_block/power_supply/linear_regulator/mic522533/adafruit/adaf_90b439/README.md) | U1 mic5225-3.3 (unmatched) · [C6 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C7 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Thermocouple SPI and status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=90b439&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_90b439](../../navigation/functional_block/connector/header/adafruit/adaf_90b439/README.md) | [JP1 HEADER-1X970MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) |
| [B6 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=90b439&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [adafruit](../../navigation/functional_block/connector/terminal/adafruit/README.md) / [adaf_90b439](../../navigation/functional_block/connector/terminal/adafruit/adaf_90b439/README.md) | X1 3.5mm term (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

THERM- reaches BIAS before R1. SDI uses D3 to reach the net called SDO_3V at U2 SDI. SDO is direct. DRDY and FAULT reach JP1. Diode networks do not establish voltage ratings.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

6 blocks · 60 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B5) | Thermocouple SPI and status | SCK, SDI and CS reach U2 via D2, D3 and D1. U2 SDI uses the SDO_3V net. SDO, DRDY and FAULT are direct. VIN, 3.3V and GND are present. |

### Signal connections

Each row follows one net. Length covers all track segments on that net, excluding arcs, zones and via barrels.

| Contact | Signal | Direct contacts | Resistor and capacitor branches | Track mm |
|---|---|---|---|---:|
| JP1.8 | 3.3V | U1.5 (OUT), U2.5 (AVDD), U2.8 (DVDD) | C4 0.1uF to GND, C5 0.1uF to GND, C7 10uF to GND, R3 10K to SDO_3V, R4 10K to SCK_3V, R5 10K to ~{CS_3V} | 55.24 |
| JP1.1 | DRDY | U2.7 (~{DRDY}) | — | 22.68 |
| JP1.6 | SCK | D2.C | — | 10.82 |
| JP1.4 | SDI | D3.C | — | 8.22 |
| JP1.5 | SDO | U2.11 (SDO) | — | 2.90 |
| JP1.3 | ~{CS} | D1.C | — | 7.71 |
| JP1.2 | ~{FAULT} | U2.13 (~{FAULT}) | — | 12.19 |
<!-- catalogue-blocks:end -->
