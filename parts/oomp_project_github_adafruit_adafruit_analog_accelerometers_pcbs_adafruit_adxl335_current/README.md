# Adafruit ADXL335

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_analog_accelerometers_pcbs_adafruit_adxl335_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_analog_accelerometers_pcbs_adafruit_adxl335_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **8 of 10 eligible references (80.0%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 19 other references. The PCB contains 13 footprints. The last render placed 6 component models. Check model coverage for IC2, IC1. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C5 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C3, C4 | 3 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$5, U$8 | 2 | [`mechanical_mounting_hole_2_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC1 | ADXL33X | 16LCSP | No supported OOMP component family could be inferred. |
| IC2 | LP298XS | SOT23-5L | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **40 DRC violations** (4 errors and 36 warnings) and **11 unconnected items**. 2 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-Analog-Accelerometers-PCBs)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ff6864) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_analog_accelerometers_pcbs_adafruit_adxl335_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [motion](../../navigation/board_pattern/sensor/motion/README.md) / [acceleration](../../navigation/board_pattern/sensor/motion/acceleration/README.md) / [example_0033](../board_pattern_sensor_motion_acceleration/example/example_0033/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit ADXL335 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0585/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0639/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0829/README.md) |

[Power and data header](#circuit-1) | [Motion sensor](#circuit-2) | [Linear regulator](#circuit-3)

<a name="circuit-1"></a>
### Power and data header · JP2 · 7 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Power and data header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ff6864&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0380](../functional_block_connector_header/example/example_0380/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP2 HEADER-1X7THICKER](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |

<a name="circuit-2"></a>
### Motion sensor · IC1 · ADXL33X

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Motion sensor · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ff6864&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [motion](../../navigation/functional_block/sensor/motion/README.md) / [accelerometer](../../navigation/functional_block/sensor/motion/accelerometer/README.md) / [adxl33x](../../navigation/functional_block/sensor/motion/accelerometer/adxl33x/README.md) / [example_0001](../functional_block_sensor_motion_accelerometer_adxl33x/example/example_0001/README.md) | IC1 ADXL33X (unmatched) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |

<a name="circuit-3"></a>
### Linear regulator · IC2 · LP298XS

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Linear regulator · IC2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ff6864&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [3_3_volt](../../navigation/functional_block/power_supply/linear_regulator/3_3_volt/README.md) / [lp298x](../../navigation/functional_block/power_supply/linear_regulator/3_3_volt/lp298x/README.md) / [example_0001](../functional_block_power_supply_linear_regulator_3_3_volt_lp298x/example/example_0001/README.md)<br>↳ Input bypass · C5 10uF · +5V to GND<br>↳ Output bypass · C1 10uF · +3V3 to GND | IC2 LP298XS (unmatched) · [C5 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

ADXL335 project, generic ADXL33X symbol as in 43ba0d. X/Y/Z at pins 12/10/8 each have 100 nF as on cfe2b9. Here +5V feeds LP298XS and EN, +3V3 feeds VS. IC2 BYP is open.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

3 blocks · 32 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm markings and fitted part identity independently of the matching CAD.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B1) | Acceleration and self-test | Pins 1–7 carry +5V, +3V3, GND, ZOUT, YOUT, XOUT and ST. C4/C3/C2 shunt X/Y/Z. |

### Signal connections

Each row follows one net. Length covers all track segments on that net, excluding arcs, zones and via barrels.

| Contact | Signal | Direct contacts | Resistor and capacitor branches | Track mm |
|---|---|---|---|---:|
| JP2.2 | +3V3 | IC1.14 (VS1), IC1.15 (VS), IC2.5 (VOUT) | C1 10uF to GND | 30.92 |
| JP2.7 | ST | IC1.2 (ST) | — | 17.27 |
| JP2.6 | XOUT | IC1.12 (XOUT) | C4 0.1uF to GND | 11.15 |
| JP2.5 | YOUT | IC1.10 (YOUT) | C3 0.1uF to GND | 8.68 |
| JP2.4 | ZOUT | IC1.8 (ZOUT) | C2 0.1uF to GND | 8.96 |
<!-- catalogue-blocks:end -->
