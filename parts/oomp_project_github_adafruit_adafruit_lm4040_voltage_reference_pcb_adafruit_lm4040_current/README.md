# Adafruit LM4040

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_lm4040_voltage_reference_pcb_adafruit_lm4040_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_lm4040_voltage_reference_pcb_adafruit_lm4040_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **5 of 7 eligible references (71.4%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 12 other references. The PCB contains 10 footprints. The last render placed 5 component models. Check model coverage for D1, D2.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2 | 2 | [`electronic_resistor_0805_750_ohm`](https://oom.lt/electronic_resistor_0805_750_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R4 | 2 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | LM4040AIM3-2.0/NOPB | SOT23-R | Component family was inferred, but package size was not. |
| D2 | LM4040AIM3-4.1/NOPB | SOT23-R | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **6 DRC violations** (0 errors and 6 warnings) and **4 unconnected items**. 2 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-LM4040-Voltage-Reference-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=68b190) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_lm4040_voltage_reference_pcb_adafruit_lm4040_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [analog](../../navigation/board_pattern/analog/README.md) / [voltage_reference](../../navigation/board_pattern/analog/voltage_reference/README.md) / [example_0001](../board_pattern_analog_voltage_reference/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit LM4040 modules">](oomp_normalized/presentation/module_square.svg)

[Rail bias](#circuit-1) | [Shunt reference](#circuit-2) | [Power header](#circuit-3)

<a name="circuit-1"></a>
### Rail bias · 2 × 10K · 2 × 750

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Rail bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=68b190&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0284](../functional_block_analog_rail_bias/example/example_0284/README.md) | [R3 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B2 · Rail bias · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=68b190&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0285](../functional_block_analog_rail_bias/example/example_0285/README.md) | [R4 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B3 · Rail bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=68b190&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0286](../functional_block_analog_rail_bias/example/example_0286/README.md) | [R1 750](https://oom.lt/electronic_resistor_0805_750_ohm) |
| [B4 · Rail bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=68b190&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0287](../functional_block_analog_rail_bias/example/example_0287/README.md) | [R2 750](https://oom.lt/electronic_resistor_0805_750_ohm) |

<a name="circuit-2"></a>
### Shunt reference · LM4040AIM3-2.0/NOPB · LM4040AIM3-4.1/NOPB

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Shunt reference · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=68b190&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [shunt_reference](../../navigation/functional_block/analog/shunt_reference/README.md) / [lm4040](../../navigation/functional_block/analog/shunt_reference/lm4040/README.md) / [example_0001](../functional_block_analog_shunt_reference_lm4040/example/example_0001/README.md) | D1 LM4040AIM3-2.0/NOPB (unmatched) |
| [B6 · Shunt reference · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=68b190&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [shunt_reference](../../navigation/functional_block/analog/shunt_reference/README.md) / [lm4040](../../navigation/functional_block/analog/shunt_reference/lm4040/README.md) / [example_0002](../functional_block_analog_shunt_reference_lm4040/example/example_0002/README.md) | D2 LM4040AIM3-4.1/NOPB (unmatched) |

<a name="circuit-3"></a>
### Power header · JP1 · 4 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Power header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=68b190&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0528](../functional_block_connector_header/example/example_0528/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP1 HEADER-1X4ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

7 blocks · 18 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
