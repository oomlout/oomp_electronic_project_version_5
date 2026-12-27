# Adafruit STEMMA Reflective Photo Interrupt Sensor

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

OOMP matched **11 of 14 eligible references (78.6%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 33 other references. The PCB contains 36 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R4 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_33000_ohm`](https://oom.lt/electronic_resistor_0603_33000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$1, U$8 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| OP1 | TCRT1000_VERT | TCRT1000 | No supported OOMP component family could be inferred. |
| R5 | 3314J-1-201E | RTRIM3314J | PCB pad count or mounting type conflicts with the inferred part. |
| X4 | JST PH 3 | JSTPH3 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-STEMMA-Reflective-Photo-Interrupt-Sensor-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b08476) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_stemma_reflective_photo_interrupt_sensor_pcb_adafruit_stemma_reflective_photo_interrupt_sensor_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor_breakout](../../navigation/board_pattern/sensor_breakout/README.md) / [adafruit](../../navigation/board_pattern/sensor_breakout/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit STEMMA Reflective Photo Interrupt Sensor modules">](oomp_normalized/presentation/module_square.svg)

[Sensor](#sensor-blocks) | [Indicator](#indicator-blocks) | [Connector](#connector-blocks)

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reflective sensor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b08476&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [optical](../../navigation/functional_block/sensor/optical/README.md) / [reflective](../../navigation/functional_block/sensor/optical/reflective/README.md) / [tcrt1000](../../navigation/functional_block/sensor/optical/reflective/tcrt1000/README.md) / [adafruit](../../navigation/functional_block/sensor/optical/reflective/tcrt1000/adafruit/README.md) / [adaf_b08476](../../navigation/functional_block/sensor/optical/reflective/tcrt1000/adafruit/adaf_b08476/README.md) | OP1 TCRT1000_VERT (unmatched) · [R2 100](https://oom.lt/electronic_resistor_0603_100_ohm) · R5 3314J-1-201E (unmatched) · [R4 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b08476&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [adafruit](../../navigation/functional_block/indicator/status/power/adafruit/README.md) / [adaf_b685e6](../../navigation/functional_block/indicator/status/power/adafruit/adaf_b685e6/README.md) | [D2 GREEN](https://oom.lt/electronic_led_0603_green) · [R3 33K](https://oom.lt/electronic_resistor_0603_33000_ohm) · SJ1 SOLDERJUMPER_CLOSED (unmatched) |
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b08476&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_b08476](../../navigation/functional_block/indicator/activity/adafruit/adaf_b08476/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · SJ2 SOLDERJUMPER_CLOSED (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Reflective sensor output](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b08476&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_8776b1](../../navigation/functional_block/connector/header/adafruit/adaf_8776b1/README.md) | [JP1 0.1" Header](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B5 · Reflective sensor output](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b08476&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_b08476](../../navigation/functional_block/connector/header/adafruit/adaf_b08476/README.md) | [JP2 0.1" Header](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B6 · Jst](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b08476&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [adafruit](../../navigation/functional_block/connector/jst/adafruit/README.md) / [adaf_7e0ec4](../../navigation/functional_block/connector/jst/adafruit/adaf_7e0ec4/README.md) | X4 JST PH 3 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

OP1 collector SIGNAL has a 10 kΩ pull-up and optional D1 path via SJ2. R5 wiper takes VIN through the adjustable branch and R2 to LEDA. R5 pin 1 is open. SJ1 controls the separate power LED.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

6 blocks · 36 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B4) | Reflective sensor output | SIGNAL is OP1 collector with R4 to VIN and a possible LED load through SJ2. VIN and GND also reach X4. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B5) | Reflective sensor output | SIGNAL is OP1 collector with R4 to VIN and a possible LED load through SJ2. VIN and GND also reach X4. |

### Signal connections

Each row follows one net. Length covers all track segments on that net, excluding arcs, zones and via barrels.

| Contact | Signal | Direct contacts | Resistor and capacitor branches | Track mm |
|---|---|---|---|---:|
| JP1.1 | SIGNAL | JP2.1, OP1.COL, SJ2.2, X4.3 | R4 10K to VIN | 39.86 |
| JP2.1 | SIGNAL | JP1.1, OP1.COL, SJ2.2, X4.3 | R4 10K to VIN | 39.86 |
<!-- catalogue-blocks:end -->
