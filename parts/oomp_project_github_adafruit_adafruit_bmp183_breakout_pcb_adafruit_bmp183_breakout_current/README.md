# Adafruit BMP183 Breakout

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

OOMP matched **10 of 12 eligible references (83.3%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 15 other references. The PCB contains 16 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1, D2, D3 | 3 | [`electronic_diode_switching_sod_323_onsemi_1n4148ws`](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R4 | 2 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$7, U$8 | 2 | [`mechanical_mounting_hole_2_2_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_2_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U2 | MIC5225-3.3 | SOT23-5 | No supported OOMP component family could be inferred. |
| U3 | BMP183 | BMP18X_EXTENDED | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-BMP183-Breakout-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d6cbe3) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_bmp183_breakout_pcb_adafruit_bmp183_breakout_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor_breakout](../../navigation/board_pattern/sensor_breakout/README.md) / [adafruit](../../navigation/board_pattern/sensor_breakout/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit BMP183 Breakout modules">](oomp_normalized/presentation/module_square.svg)

[Level translation](#level-translation-blocks) | [Power supply](#power-supply-blocks) | [Sensor](#sensor-blocks) | [Connector](#connector-blocks)

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Clock diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d6cbe3&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [diode](../../navigation/functional_block/level_translation/diode/README.md) / [adafruit](../../navigation/functional_block/level_translation/diode/adafruit/README.md) / [adaf_d6cbe3](../../navigation/functional_block/level_translation/diode/adafruit/adaf_d6cbe3/README.md) | [D2 1n4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) (candidate) · [R1 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B2 · Data diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d6cbe3&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [diode](../../navigation/functional_block/level_translation/diode/README.md) / [adafruit](../../navigation/functional_block/level_translation/diode/adafruit/README.md) / [adaf_d6cbe3_b2](../../navigation/functional_block/level_translation/diode/adafruit/adaf_d6cbe3_b2/README.md) | [D3 1n4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) (candidate) · [R4 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B6 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d6cbe3&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [diode](../../navigation/functional_block/level_translation/diode/README.md) / [adafruit](../../navigation/functional_block/level_translation/diode/adafruit/README.md) / [adaf_d6cbe3_b6](../../navigation/functional_block/level_translation/diode/adafruit/adaf_d6cbe3_b6/README.md) | [D1 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) (candidate) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · MIC5225-3.3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d6cbe3&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic522533](../../navigation/functional_block/power_supply/linear_regulator/mic522533/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/mic522533/adafruit/README.md) / [adaf_c88f3e_b3](../../navigation/functional_block/power_supply/linear_regulator/mic522533/adafruit/adaf_c88f3e_b3/README.md) | U2 MIC5225-3.3 (unmatched) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · BMP183](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d6cbe3&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [environmental](../../navigation/functional_block/sensor/environmental/README.md) / [bmp183](../../navigation/functional_block/sensor/environmental/bmp183/README.md) / [adafruit](../../navigation/functional_block/sensor/environmental/bmp183/adafruit/README.md) / [adaf_d6cbe3](../../navigation/functional_block/sensor/environmental/bmp183/adafruit/adaf_d6cbe3/README.md) | U3 BMP183 (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · BMP183 SPI](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d6cbe3&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_d6cbe3](../../navigation/functional_block/connector/header/adafruit/adaf_d6cbe3/README.md) | [JP2 HEADER-1X770MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

BMP183 SDO reaches JP2 directly. SCK and SDI have sensor-side pull-ups to +3V3, CS has a diode only. U2 EN follows +5V. Generic 1N4148 markings do not establish vendor or suffix.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

6 blocks · 33 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B5) | BMP183 SPI | Pins 4/6/7 reach SCK, SDI and CSB through D2/D3/D1. Pin 5 carries SDO directly. +5V, +3V3 and GND are exposed. |

### Signal connections

Each row follows one net. Length covers all track segments on that net, excluding arcs, zones and via barrels.

| Contact | Signal | Direct contacts | Resistor and capacitor branches | Track mm |
|---|---|---|---|---:|
| JP2.2 | +3V3 | U2.5 (OUT), U3.2 (VDD), U3.3 (VDDIO) | C1 10uF to GND, R1 10K to SCK_3.3V, R4 10K to SDI_3.3V | 41.14 |
| JP2.7 | CS_5V | D1.C | — | 3.47 |
| JP2.4 | SCK_5.0V | D2.C | — | 5.07 |
| JP2.6 | SDI_5.0V | D3.C | — | 3.64 |
| JP2.5 | SDO | U3.4 (SDO) | — | 9.21 |
<!-- catalogue-blocks:end -->
