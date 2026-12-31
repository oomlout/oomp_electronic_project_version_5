# TPS62827 3.3V Buck Converter

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_tps62827_pcb_tps62827_3_3_v_buck_converter_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_tps62827_pcb_tps62827_3_3_v_buck_converter_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **10 of 13 eligible references (76.9%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 19 other references. The PCB contains 18 footprints. The last render placed 9 component models. Check model coverage for IC2, L1, R2. The match total includes 1 mounting hole. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3 | 3 | [`electronic_capacitor_0805_22_micro_farad`](https://oom.lt/electronic_capacitor_0805_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C4 | 1 | [`electronic_capacitor_0603_120_pico_farad`](https://oom.lt/electronic_capacitor_0603_120_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R3 | 2 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$9 | 1 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC2 | TPS6282X | VSON_6 | No supported OOMP component family could be inferred. |
| L1 | SDER041H-2R2MS | INDUCTOR_4X4MM_SRP0415 | No supported OOMP component family could be inferred. |
| R2 | 450K | 0603-NO | The exact normalized component is not present in the OOMP parts directory. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **73 DRC violations** (22 errors and 51 warnings) and **14 unconnected items**. 4 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-TPS62827-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35ae98) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_tps62827_pcb_tps62827_3_3_v_buck_converter_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [power](../../navigation/board_pattern/power/README.md) / [converter](../../navigation/board_pattern/power/converter/README.md) / [example_0001](../board_pattern_power_converter/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit TPS62827 3.3 V Buck Converter modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Indicator LED](../component_role_indicator_led/example/example_0196/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0132/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0176/README.md) |

[Power and data header](#circuit-1) | [Switching converter](#circuit-2) | [Feedback](#circuit-3) | [PGOOD light](#circuit-4)

<a name="circuit-1"></a>
### Power and data header · JP1 · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Power and data header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35ae98&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [power_enable](../../navigation/functional_block/connector/header/power_enable/README.md) / [example_0001](../functional_block_connector_header_power_enable/example/example_0001/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP1 HEADER-1X4ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-2"></a>
### Switching converter · IC2 · TPS6282X

A switching converter changes the supply voltage.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Switching converter · IC2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35ae98&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [buck](../../navigation/functional_block/power_supply/switching_converter/buck/README.md) / [tps6282x](../../navigation/functional_block/power_supply/switching_converter/buck/tps6282x/README.md) / [example_0001](../functional_block_power_supply_switching_converter_buck_tps6282x/example/example_0001/README.md)<br>↳ Input bypass · C2 22uF · VIN to GND | IC2 TPS6282X (unmatched) · L1 SDER041H-2R2MS (unmatched) · [C2 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) · [C1 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) · [C3 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) · [R1 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) |

<a name="circuit-3"></a>
### Feedback · R2 · 450K

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Feedback · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35ae98&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [feedback](../../navigation/functional_block/power_supply/feedback/README.md) / [divider](../../navigation/functional_block/power_supply/feedback/divider/README.md) / [feedforward](../../navigation/functional_block/power_supply/feedback/divider/feedforward/README.md) / [example_0001](../functional_block_power_supply_feedback_divider_feedforward/example/example_0001/README.md) | R2 450K (unmatched) · [R3 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) · [C4 120pF](https://oom.lt/electronic_capacitor_0603_120_pico_farad) |

<a name="circuit-4"></a>
### PGOOD light · D1 · green

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · PGOOD light · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35ae98&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power_good](../../navigation/functional_block/indicator/status/power_good/README.md) / [example_0003](../functional_block_indicator_status_power_good/example/example_0003/README.md) | [D1 green](https://oom.lt/electronic_led_0603_green) · [R4 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

L1 feeds the nominal 3.3 V rail. C4 spans R2. The green LED shares its anode with PGOOD.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

4 blocks · 30 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Verify fitted IC2 and L1. The board legend and generic TPS6282X symbol give different nominal ratings.
<!-- catalogue-blocks:end -->
