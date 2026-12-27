# Adafruit BMP388

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_bmp3xx_pcb_adafruit_bmp388_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_bmp3xx_pcb_adafruit_bmp388_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

[![Studio render of the populated PCB](oomp_normalized/presentation/previews/pcb_studio.webp)](oomp_normalized/presentation/images/pcb_studio.png)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## OOMP component placement

[![OOMP component placement](oomp_normalized/presentation/previews/board.webp)](oomp_normalized/presentation/data/generated_data/src/board.png)

## Other board views

| KiCad populated view | Isometric view |
| :---: | :---: |
| [![KiCad populated view](oomp_normalized/presentation/previews/pcb_3d_populated.webp)](oomp_normalized/presentation/images/pcb_3d_populated.png) | [![Isometric view](oomp_normalized/presentation/previews/pcb_isometric.webp)](oomp_normalized/presentation/images/pcb_isometric.png) |

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **11 of 13 eligible references (84.6%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 26 other references. The PCB contains 18 footprints. The last render placed 7 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D2 | 1 | [`electronic_diode_switching_sod_323_onsemi_1n4148ws`](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| IC1 | 1 | [`electronic_sensor_pressure_temperature_lga_10_bosch_bmp388`](https://oom.lt/electronic_sensor_pressure_temperature_lga_10_bosch_bmp388) | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R4 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3 | 1 | [`electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin`](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | placed |
| U$7, U$8 | 2 | [`mechanical_mounting_hole_2_2_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_2_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| Q1 | 2N7002D | SOT363 | Component family was inferred, but package size was not. |
| U2 | MIC5225-3.3 | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **234 DRC violations** (2 errors and 232 warnings) and **3 unconnected items**. 3 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-BMP3xx-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382387) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_bmp3xx_pcb_adafruit_bmp388_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor_breakout](../../navigation/board_pattern/sensor_breakout/README.md) / [adafruit](../../navigation/board_pattern/sensor_breakout/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit BMP388 modules">](oomp_normalized/presentation/module_square.svg)

[Sensor](#sensor-blocks) | [Configuration](#configuration-blocks) | [Level translation](#level-translation-blocks) | [Power supply](#power-supply-blocks) | [Connector](#connector-blocks)

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Pressure sensor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382387&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [environmental](../../navigation/functional_block/sensor/environmental/README.md) / [bmp388](../../navigation/functional_block/sensor/environmental/bmp388/README.md) / [adafruit](../../navigation/functional_block/sensor/environmental/bmp388/adafruit/README.md) / [adaf_382387](../../navigation/functional_block/sensor/environmental/bmp388/adafruit/adaf_382387/README.md) | [IC1 BMP388](https://oom.lt/electronic_sensor_pressure_temperature_lga_10_bosch_bmp388) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · CS bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382387&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [chip_select](../../navigation/functional_block/configuration/chip_select/README.md) / [adafruit](../../navigation/functional_block/configuration/chip_select/adafruit/README.md) / [adaf_382387](../../navigation/functional_block/configuration/chip_select/adafruit/adaf_382387/README.md) | [D2 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) · [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B3 · Resistor array](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382387&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [adafruit](../../navigation/functional_block/configuration/resistor_network/adafruit/README.md) / [adaf_382387](../../navigation/functional_block/configuration/resistor_network/adafruit/adaf_382387/README.md) | [R3 10K](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) |
| [B6 · Address bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382387&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address_bias](../../navigation/functional_block/configuration/address_bias/README.md) / [adafruit](../../navigation/functional_block/configuration/address_bias/adafruit/README.md) / [adaf_712b5c](../../navigation/functional_block/configuration/address_bias/adafruit/adaf_712b5c/README.md) | [R4 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Bus translation](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382387&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [dual_i2c](../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) / [adafruit](../../navigation/functional_block/level_translation/mosfet/dual_i2c/adafruit/README.md) / [adaf_382387](../../navigation/functional_block/level_translation/mosfet/dual_i2c/adafruit/adaf_382387/README.md) | Q1 2N7002D (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · MIC5225-3.3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382387&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic522533](../../navigation/functional_block/power_supply/linear_regulator/mic522533/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/mic522533/adafruit/README.md) / [adaf_267362](../../navigation/functional_block/power_supply/linear_regulator/mic522533/adafruit/adaf_267362/README.md) | U2 MIC5225-3.3 (unmatched) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · BMP388 bus and interrupt](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382387&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_382387](../../navigation/functional_block/connector/header/adafruit/adaf_382387/README.md) | [JP1 HEADER-1X870MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Q1 translates clock and data, R3 pulls both sides. D2 cathode faces CS, R1 biases CS_3V. SDO/ADR pulls to 3.3V. Diode suffix unknown.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

7 blocks · 49 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B7) | BMP388 bus and interrupt | SCK/SCL and SDI/SDA pass Q1. CS reaches D2. SDO/ADR and INT reach IC1 directly. |
<!-- catalogue-blocks:end -->
