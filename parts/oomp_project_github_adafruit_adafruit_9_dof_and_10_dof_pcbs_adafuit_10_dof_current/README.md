# Adafuit_10DOF

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_9_dof_and_10_dof_pcbs_adafuit_10_dof_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_9_dof_and_10_dof_pcbs_adafuit_10_dof_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **23 of 27 eligible references (85.2%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 30 other references. The PCB contains 33 footprints. The last render placed 19 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_10_nano_farad`](https://oom.lt/electronic_capacitor_0805_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2 | 1 | [`electronic_capacitor_0805_470_nano_farad`](https://oom.lt/electronic_capacitor_0805_470_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3, C4 | 2 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C5, C8, C9 | 3 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C6 | 1 | [`electronic_capacitor_0805_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0805_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C7 | 1 | [`electronic_capacitor_0805_220_nano_farad`](https://oom.lt/electronic_capacitor_0805_220_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| Q1, Q2 | 2 | [`electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138`](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2, R3, R4, R5, R6, R7 | 7 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$28, U$29, U$30, U$31 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U1 | L3GD20 | L3G4200D_LGA16L | No supported OOMP component family could be inferred. |
| U2 | LSM303DLHC | LGA14 | No supported OOMP component family could be inferred. |
| U3 | BMP180 | BMP180_EXTENDED | No supported OOMP component family could be inferred. |
| U4 | MIC5225-3.3 | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **286 DRC violations** (4 errors and 282 warnings) and **9 unconnected items**. 4 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-9-DOF-and-10-DOF-PCBs)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cc8a6e) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_9_dof_and_10_dof_pcbs_adafuit_10_dof_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor_breakout](../../navigation/board_pattern/sensor_breakout/README.md) / [i2c](../../navigation/board_pattern/sensor_breakout/i2c/README.md) / [adafruit](../../navigation/board_pattern/sensor_breakout/i2c/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafuit 10 DOF modules">](oomp_normalized/presentation/module_square.svg)

[Level translation](#level-translation-blocks) | [Power supply](#power-supply-blocks) | [Sensor](#sensor-blocks) | [Analog](#analog-blocks) | [Connector](#connector-blocks)

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Bus translation](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cc8a6e&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [bus_channel](../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) / [adafruit](../../navigation/functional_block/level_translation/mosfet/bus_channel/adafruit/README.md) / [adaf_cc8a6e_b1](../../navigation/functional_block/level_translation/mosfet/bus_channel/adafruit/adaf_cc8a6e_b1/README.md) | [Q1 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) · [R5 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) · [R6 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B2 · Bus translation](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cc8a6e&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [bus_channel](../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) / [adafruit](../../navigation/functional_block/level_translation/mosfet/bus_channel/adafruit/README.md) / [adaf_cc8a6e_b2_revision_2](../../navigation/functional_block/level_translation/mosfet/bus_channel/adafruit/adaf_cc8a6e_b2_revision_2/README.md) | [Q2 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) · [R4 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) · [R7 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · MIC5225-3.3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cc8a6e&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic522533](../../navigation/functional_block/power_supply/linear_regulator/mic522533/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/mic522533/adafruit/README.md) / [adaf_cc8a6e_b3](../../navigation/functional_block/power_supply/linear_regulator/mic522533/adafruit/adaf_cc8a6e_b3/README.md) | U4 MIC5225-3.3 (unmatched) · [C8 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C9 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · BMP180](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cc8a6e&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [environmental](../../navigation/functional_block/sensor/environmental/README.md) / [bmp180](../../navigation/functional_block/sensor/environmental/bmp180/README.md) / [adafruit](../../navigation/functional_block/sensor/environmental/bmp180/adafruit/README.md) / [adaf_cc8a6e_b4](../../navigation/functional_block/sensor/environmental/bmp180/adafruit/adaf_cc8a6e_b4/README.md) | U3 BMP180 (unmatched) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B5 · L3GD20](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cc8a6e&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [motion](../../navigation/functional_block/sensor/motion/README.md) / [l3gd20](../../navigation/functional_block/sensor/motion/l3gd20/README.md) / [adafruit](../../navigation/functional_block/sensor/motion/l3gd20/adafruit/README.md) / [adaf_cc8a6e_b5](../../navigation/functional_block/sensor/motion/l3gd20/adafruit/adaf_cc8a6e_b5/README.md) | U1 L3GD20 (unmatched) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B6 · LSM303DLHC](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cc8a6e&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [motion](../../navigation/functional_block/sensor/motion/README.md) / [lsm303dlhc](../../navigation/functional_block/sensor/motion/lsm303dlhc/README.md) / [adafruit](../../navigation/functional_block/sensor/motion/lsm303dlhc/adafruit/README.md) / [adaf_cc8a6e_b6](../../navigation/functional_block/sensor/motion/lsm303dlhc/adafruit/adaf_cc8a6e_b6/README.md) | U2 LSM303DLHC (unmatched) · [C5 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cc8a6e&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_cc8a6e_b7](../../navigation/functional_block/analog/capacitor/adafruit/adaf_cc8a6e_b7/README.md) | [C7 0.22µF](https://oom.lt/electronic_capacitor_0805_220_nano_farad) |
| [B8 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cc8a6e&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_cc8a6e_b8_revision_2](../../navigation/functional_block/analog/capacitor/adafruit/adaf_cc8a6e_b8_revision_2/README.md) | [C1 10nF](https://oom.lt/electronic_capacitor_0805_10_nano_farad) |
| [B9 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cc8a6e&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_cc8a6e_b9_revision_2](../../navigation/functional_block/analog/capacitor/adafruit/adaf_cc8a6e_b9_revision_2/README.md) | [C6 4.7uF](https://oom.lt/electronic_capacitor_0805_4_7_micro_farad) |
| [B10 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cc8a6e&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_cc8a6e_b10_revision_2](../../navigation/functional_block/analog/capacitor/adafruit/adaf_cc8a6e_b10_revision_2/README.md) | [C2 470nF](https://oom.lt/electronic_capacitor_0805_470_nano_farad) |
| [B11 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cc8a6e&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_cc8a6e_b11](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_cc8a6e_b11/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B12 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cc8a6e&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_cc8a6e_b12_revision_2](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_cc8a6e_b12_revision_2/README.md) | [R2 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B13 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cc8a6e&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_cc8a6e_b13_revision_2](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_cc8a6e_b13_revision_2/README.md) | [R3 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cc8a6e&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_cc8a6e_b14](../../navigation/functional_block/connector/header/adafruit/adaf_cc8a6e_b14/README.md) | [JP1 HEADER-1X10ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

14 blocks · 90 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

L3GD20 value uses GYRO_L3G2400D symbol.
<!-- catalogue-blocks:end -->
