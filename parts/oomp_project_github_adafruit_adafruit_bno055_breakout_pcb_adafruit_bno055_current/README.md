# Adafruit BNO055

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_bno055_breakout_pcb_adafruit_bno055_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_bno055_breakout_pcb_adafruit_bno055_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **23 of 26 eligible references (88.5%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 30 other references. The PCB contains 31 footprints. The last render placed 18 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0805_22_pico_farad`](https://oom.lt/electronic_capacitor_0805_22_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3, C4 | 2 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C5, C6 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | [`electronic_diode_switching_sod_323_onsemi_1n4148ws`](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| Q1, Q2 | 2 | [`electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138`](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R4, R5, R6, R7, R8, R9, R10 | 8 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$29, U$30, U$31, U$32 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U1 | MIC5225-3.3 | SOT23-5 | No supported OOMP component family could be inferred. |
| U$2 | BNO055 | BNO055 | No supported OOMP component family could be inferred. |
| Y1 | 32.768kHz | CRYSTAL_8X3.8 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **69 DRC violations** (14 errors and 55 warnings) and **16 unconnected items**. 3 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-BNO055-Breakout-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6dc38a) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_bno055_breakout_pcb_adafruit_bno055_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor_breakout](../../navigation/board_pattern/sensor_breakout/README.md) / [i2c](../../navigation/board_pattern/sensor_breakout/i2c/README.md) / [adafruit](../../navigation/board_pattern/sensor_breakout/i2c/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit BNO055 modules">](oomp_normalized/presentation/module_square.svg)

[Level translation](#level-translation-blocks) | [Power supply](#power-supply-blocks) | [Sensor](#sensor-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Clock](#clock-blocks) | [Connector](#connector-blocks) | [Programming](#programming-blocks)

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Bus translation](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6dc38a&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [bus_channel](../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) / [adafruit](../../navigation/functional_block/level_translation/mosfet/bus_channel/adafruit/README.md) / [adaf_6dc38a](../../navigation/functional_block/level_translation/mosfet/bus_channel/adafruit/adaf_6dc38a/README.md) | [Q1 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) · [R6 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) · [R8 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B2 · Bus translation](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6dc38a&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [bus_channel](../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) / [adafruit](../../navigation/functional_block/level_translation/mosfet/bus_channel/adafruit/README.md) / [adaf_6dc38a_b2](../../navigation/functional_block/level_translation/mosfet/bus_channel/adafruit/adaf_6dc38a_b2/README.md) | [Q2 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) · [R7 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) · [R9 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · MIC5225-3.3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6dc38a&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic522533](../../navigation/functional_block/power_supply/linear_regulator/mic522533/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/mic522533/adafruit/README.md) / [adaf_6dc38a](../../navigation/functional_block/power_supply/linear_regulator/mic522533/adafruit/adaf_6dc38a/README.md) | U1 MIC5225-3.3 (unmatched) · [C5 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C6 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B15 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6dc38a&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_6dc38a](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_6dc38a/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · BNO055](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6dc38a&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [motion](../../navigation/functional_block/sensor/motion/README.md) / [bno055](../../navigation/functional_block/sensor/motion/bno055/README.md) / [adafruit](../../navigation/functional_block/sensor/motion/bno055/adafruit/README.md) / [adaf_6dc38a](../../navigation/functional_block/sensor/motion/bno055/adafruit/adaf_6dc38a/README.md) | U$2 BNO055 (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6dc38a&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_6dc38a](../../navigation/functional_block/analog/capacitor/adafruit/adaf_6dc38a/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B6 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6dc38a&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_6dc38a_b6](../../navigation/functional_block/analog/capacitor/adafruit/adaf_6dc38a_b6/README.md) | [C1 22pF](https://oom.lt/electronic_capacitor_0805_22_pico_farad) |
| [B7 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6dc38a&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_6dc38a_b7](../../navigation/functional_block/analog/capacitor/adafruit/adaf_6dc38a_b7/README.md) | [C2 22pF](https://oom.lt/electronic_capacitor_0805_22_pico_farad) |
| [B8 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6dc38a&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [adafruit](../../navigation/functional_block/analog/diode/adafruit/README.md) / [adaf_6dc38a](../../navigation/functional_block/analog/diode/adafruit/adaf_6dc38a/README.md) | [D1 1n4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |
| [B9 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6dc38a&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_6dc38a](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_6dc38a/README.md) | [R3 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B10 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6dc38a&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_6dc38a_b10](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_6dc38a_b10/README.md) | [R4 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Address bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6dc38a&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address_bias](../../navigation/functional_block/configuration/address_bias/README.md) / [adafruit](../../navigation/functional_block/configuration/address_bias/adafruit/README.md) / [adaf_6dc38a](../../navigation/functional_block/configuration/address_bias/adafruit/adaf_6dc38a/README.md) | [R5 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Crystal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6dc38a&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [adafruit](../../navigation/functional_block/clock/crystal/adafruit/README.md) / [adaf_6dc38a](../../navigation/functional_block/clock/crystal/adafruit/adaf_6dc38a/README.md) | Y1 32.768kHz (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6dc38a&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_6dc38a](../../navigation/functional_block/connector/header/adafruit/adaf_6dc38a/README.md) | [JP2 HEADER-1X476MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B14 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6dc38a&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_6dc38a_b14](../../navigation/functional_block/connector/header/adafruit/adaf_6dc38a_b14/README.md) | [JP1 HEADER-1X676MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6dc38a&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [adafruit](../../navigation/functional_block/programming/reset_bias/adafruit/README.md) / [adaf_6dc38a](../../navigation/functional_block/programming/reset_bias/adafruit/adaf_6dc38a/README.md) | [R10 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

16 blocks · 74 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
