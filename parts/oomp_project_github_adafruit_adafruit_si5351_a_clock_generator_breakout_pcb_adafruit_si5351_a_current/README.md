# Adafruit Si5351A

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_si5351_a_clock_generator_breakout_pcb_adafruit_si5351_a_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_si5351_a_clock_generator_breakout_pcb_adafruit_si5351_a_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **13 of 19 eligible references (68.4%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 22 other references. The PCB contains 23 footprints. The last render placed 11 component models. Check model coverage for U1, X2, Y1, X3, U2, X1. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0805_470_nano_farad`](https://oom.lt/electronic_capacitor_0805_470_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3, C5 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| Q1, Q2 | 2 | [`electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138`](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5, R6, R7, R8 | 4 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$10, U$11 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U1 | Si5351A-B-GT | MSOP10 | No supported OOMP component family could be inferred. |
| U2 | RT9193 | SOT23-5 | No supported OOMP component family could be inferred. |
| X1 | SMACONNECTOR_EDGE | SMA_EDGELAUNCH | No supported OOMP component family could be inferred. |
| X2 | SMACONNECTOR_EDGE | SMA_EDGELAUNCH | No supported OOMP component family could be inferred. |
| X3 | SMACONNECTOR_EDGE | SMA_EDGELAUNCH | No supported OOMP component family could be inferred. |
| Y1 | 25MHz | CRYSTAL_3.2X2.5 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **46 DRC violations** (6 errors and 40 warnings) and **26 unconnected items**. 6 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-Si5351A-Clock-Generator-Breakout-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef6f1a) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_si5351_a_clock_generator_breakout_pcb_adafruit_si5351_a_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [clock](../../navigation/board_pattern/clock/README.md) / [generator](../../navigation/board_pattern/clock/generator/README.md) / [example_0002](../board_pattern_clock_generator/example/example_0002/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit Si5351 A modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0957/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0448/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0540/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0853/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0584/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0761/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Bus channel](#circuit-1) | [Linear regulator](#circuit-2) | [Crystal](#circuit-3) | [Generator](#circuit-4) | [Coaxial](#circuit-5) | [I²C header](#circuit-6) | [VDD rail bypass](#circuit-7)

<a name="circuit-1"></a>
### Bus channel · 2 × BSS138

The MOSFET circuit connects signals that use different logic voltages.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Bus channel · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef6f1a&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [bus_channel](../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) / [example_0049](../functional_block_level_translation_mosfet_bus_channel/example/example_0049/README.md) | [Q1 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) · [R6 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) · [R7 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B2 · Bus channel · Q2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef6f1a&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [bus_channel](../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) / [example_0068](../functional_block_level_translation_mosfet_bus_channel/example/example_0068/README.md) | [Q2 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) · [R5 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) · [R8 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

<a name="circuit-2"></a>
### Linear regulator · U2 · RT9193

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef6f1a&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [rt9193](../../navigation/functional_block/power_supply/linear_regulator/rt9193/README.md) / [example_0008](../functional_block_power_supply_linear_regulator_rt9193/example/example_0008/README.md)<br>↳ Input bypass · C5 10µF · VIN to GND<br>↳ Output bypass · C3 10µF · VDD to GND | U2 RT9193 (unmatched) · [C3 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C5 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-3"></a>
### Crystal · Y1 · 25MHz

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Crystal · Y1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef6f1a&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0060](../functional_block_clock_crystal/example/example_0060/README.md) | Y1 25MHz (unmatched) |

<a name="circuit-4"></a>
### Generator · U1 · Si5351A-B-GT

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Generator · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef6f1a&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [generator](../../navigation/functional_block/clock/generator/README.md) / [si5351](../../navigation/functional_block/clock/generator/si5351/README.md) / [example_0001](../functional_block_clock_generator_si5351/example/example_0001/README.md)<br>↳ Local bypass · C1 0.47uF · VDD to GND (inferred, 2.01 mm) | U1 Si5351A-B-GT (unmatched) |
| [B10 · Local bypass for U1 (inferred) · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef6f1a&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0757](../functional_block_power_supply_bypass/example/example_0757/README.md) | [C1 0.47uF](https://oom.lt/electronic_capacitor_0805_470_nano_farad) |

<a name="circuit-5"></a>
### Coaxial · 3 × SMACONNECTOR_EDGE

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Coaxial · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef6f1a&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [coaxial](../../navigation/functional_block/connector/coaxial/README.md) / [example_0004](../functional_block_connector_coaxial/example/example_0004/README.md) | X1 SMACONNECTOR_EDGE (unmatched) |
| [B7 · Coaxial · X2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef6f1a&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [coaxial](../../navigation/functional_block/connector/coaxial/README.md) / [example_0005](../functional_block_connector_coaxial/example/example_0005/README.md) | X2 SMACONNECTOR_EDGE (unmatched) |
| [B8 · Coaxial · X3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef6f1a&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [coaxial](../../navigation/functional_block/connector/coaxial/README.md) / [example_0006](../functional_block_connector_coaxial/example/example_0006/README.md) | X3 SMACONNECTOR_EDGE (unmatched) |

<a name="circuit-6"></a>
### I²C header · JP1 · 7 pads · 2.54 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B9 · I²C header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef6f1a&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1188](../functional_block_connector_header/example/example_1188/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [JP1 HEADER-1X7THICKER](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |

<a name="circuit-7"></a>
### VDD rail bypass · C2 · 0.47uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B11 · VDD rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef6f1a&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0757](../functional_block_power_supply_bypass/example/example_0757/README.md) | [C2 0.47uF](https://oom.lt/electronic_capacitor_0805_470_nano_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Y1 bridges XA and XB. CLK0 through CLK2 reach X1 through X3 and JP1. Q1 and Q2 couple the two I2C domains.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

11 blocks · 61 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
