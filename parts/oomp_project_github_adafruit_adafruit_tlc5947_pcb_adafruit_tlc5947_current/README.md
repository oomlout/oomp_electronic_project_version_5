# Adafruit TLC5947

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_tlc5947_pcb_adafruit_tlc5947_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_tlc5947_pcb_adafruit_tlc5947_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Front pin labels | Back pin labels |
| :---: | :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) | ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **15 of 26 eligible references (57.7%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 23 other references. The PCB contains 31 footprints. The last render placed 7 component models. Check model coverage for JP11, IC1, JP2, R1, JP8, LED1, JP3, JP4, C4, JP5, JP9, IC2, JP6, JP7, J1. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2 | 1 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| JP1, JP10 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP11 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| LED1 | 1 | [`electronic_led_0805_green`](https://oom.lt/electronic_led_0805_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1 | 1 | [`electronic_resistor_0805_3300_ohm`](https://oom.lt/electronic_resistor_0805_3300_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R2 | 1 | [`electronic_resistor_0805_470_ohm`](https://oom.lt/electronic_resistor_0805_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3 | 1 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$1, U$2, U$3, U$4 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C4 | ~1000uF | E3,5-8 | Component family was inferred, but package size was not. |
| IC1 | TLC5947-DAP | HTSSOP32DAP | No supported OOMP component family could be inferred. |
| IC2 | LM2931ADT-5.0 | TO252 | No supported OOMP component family could be inferred. |
| JP2 | HEADER-2X3 | 2X03_ROUND_70MIL | Component family was inferred, but package size was not. |
| JP3 | HEADER-2X3 | 2X03_ROUND_70MIL | Component family was inferred, but package size was not. |
| JP4 | HEADER-2X3 | 2X03_ROUND_70MIL | Component family was inferred, but package size was not. |
| JP5 | HEADER-2X3 | 2X03_ROUND_70MIL | Component family was inferred, but package size was not. |
| JP6 | HEADER-2X3 | 2X03_ROUND_70MIL | Component family was inferred, but package size was not. |
| JP7 | HEADER-2X3 | 2X03_ROUND_70MIL | Component family was inferred, but package size was not. |
| JP8 | HEADER-2X3 | 2X03_ROUND_70MIL | Component family was inferred, but package size was not. |
| JP9 | HEADER-2X3 | 2X03_ROUND_70MIL | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **276 DRC violations** (36 errors and 240 warnings) and **37 unconnected items**. 12 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-TLC5947-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a14eab) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_tlc5947_pcb_adafruit_tlc5947_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [lighting](../../navigation/board_pattern/lighting/README.md) / [led_driver](../../navigation/board_pattern/lighting/led_driver/README.md) / [example_0003](../board_pattern_lighting_led_driver/example/example_0003/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit TLC5947 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0522/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0583/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0363/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0583/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0508/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Led driver](#circuit-1) | [Indicator](#circuit-2) | [Linear regulator](#circuit-3) | [LED channels 0–2 header](#circuit-4) | [Power and data header](#circuit-5) | [Power header](#circuit-6) | [Terminal](#circuit-7) | [+24V rail bypass](#circuit-8)

<a name="circuit-1"></a>
### Led driver · IC1 · TLC5947-DAP

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Led driver · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a14eab&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [led_driver](../../navigation/functional_block/lighting/led_driver/README.md) / [tlc5947](../../navigation/functional_block/lighting/led_driver/tlc5947/README.md) / [example_0001](../functional_block_lighting_led_driver_tlc5947/example/example_0001/README.md)<br>↳ Local bypass · C1 10uF/16V · VCC to GND (inferred, 2.54 mm) | IC1 TLC5947-DAP (unmatched) · [R1 3.3K](https://oom.lt/electronic_resistor_0805_3300_ohm) · [R3 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B16 · Local bypass for IC1 (inferred) · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a14eab&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0569](../functional_block_power_supply_bypass/example/example_0569/README.md) | [C1 10uF/16V](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-2"></a>
### Indicator · LED1 · Green

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a14eab&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0080](../functional_block_indicator_status_power/example/example_0080/README.md) | [LED1 Green](https://oom.lt/electronic_led_0805_green) · [R2 470 ohm](https://oom.lt/electronic_resistor_0805_470_ohm) |

<a name="circuit-3"></a>
### Linear regulator · IC2 · LM2931ADT-5.0

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Linear regulator · IC2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a14eab&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [lm2931](../../navigation/functional_block/power_supply/linear_regulator/lm2931/README.md) / [example_0001](../functional_block_power_supply_linear_regulator_lm2931/example/example_0001/README.md)<br>↳ Input bypass · C2 1uF/50V · +24V to GND | IC2 LM2931ADT-5.0 (unmatched) · [C3 10uF/16V](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C2 1uF/50V](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |

<a name="circuit-4"></a>
### LED channels 0–2 header · 8 × 2 × 3 · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B4 · LED channels 0–2 header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a14eab&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0778](../functional_block_connector_header/example/example_0778/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/unclassified/header/2_54_mm/dual_row/README.md) | JP2 HEADER-2X3 (unmatched) |
| [B5 · LED channels 3–5 header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a14eab&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0784](../functional_block_connector_header/example/example_0784/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/unclassified/header/2_54_mm/dual_row/README.md) | JP3 HEADER-2X3 (unmatched) |
| [B6 · LED channels 6–8 header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a14eab&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0785](../functional_block_connector_header/example/example_0785/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/unclassified/header/2_54_mm/dual_row/README.md) | JP4 HEADER-2X3 (unmatched) |
| [B7 · LED channels 9–11 header · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a14eab&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0786](../functional_block_connector_header/example/example_0786/README.md)<br>JP5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/unclassified/header/2_54_mm/dual_row/README.md) | JP5 HEADER-2X3 (unmatched) |
| [B8 · LED channels 12–14 header · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a14eab&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0787](../functional_block_connector_header/example/example_0787/README.md)<br>JP6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/unclassified/header/2_54_mm/dual_row/README.md) | JP6 HEADER-2X3 (unmatched) |
| [B9 · LED channels 15–17 header · JP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a14eab&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0788](../functional_block_connector_header/example/example_0788/README.md)<br>JP7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/unclassified/header/2_54_mm/dual_row/README.md) | JP7 HEADER-2X3 (unmatched) |
| [B10 · LED channels 18–20 header · JP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a14eab&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0779](../functional_block_connector_header/example/example_0779/README.md)<br>JP8 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/unclassified/header/2_54_mm/dual_row/README.md) | JP8 HEADER-2X3 (unmatched) |
| [B11 · LED channels 21–23 header · JP9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a14eab&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0780](../functional_block_connector_header/example/example_0780/README.md)<br>JP9 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/unclassified/header/2_54_mm/dual_row/README.md) | JP9 HEADER-2X3 (unmatched) |

<a name="circuit-5"></a>
### Power and data header · 2 × 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Power and data header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a14eab&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0781](../functional_block_connector_header/example/example_0781/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP1 INPUT](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B13 · Power and data header · JP10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a14eab&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0782](../functional_block_connector_header/example/example_0782/README.md)<br>JP10 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP10 OUTPUT](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-6"></a>
### Power header · JP11 · 1 pads

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Power header · JP11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a14eab&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0783](../functional_block_connector_header/example/example_0783/README.md)<br>JP11 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) | [JP11 PINHD-1X1CB](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-7"></a>
### Terminal · J1 · 1X2-3.5MM

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Terminal · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a14eab&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0093](../functional_block_connector_terminal/example/example_0093/README.md) | [J1 1X2-3.5MM](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-8"></a>
### +24V rail bypass · C4 · ~1000uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B17 · +24V rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a14eab&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0570](../functional_block_power_supply_bypass/example/example_0570/README.md) | C4 ~1000uF (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

IC1 has 24 current outputs with IREF set by R1. Eight six-contact headers each carry three outputs and the +24V rail. IC2 supplies VCC separately. J1 pitch is 3.5 mm.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

17 blocks · 115 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B4) | LED channels 0–2 | IC1 OUT0 to OUT2 alternate with three contacts on the +24V net. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B5) | LED channels 3–5 | IC1 OUT3 to OUT5 alternate with three contacts on the +24V net. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B6) | LED channels 6–8 | IC1 OUT6 to OUT8 alternate with three contacts on the +24V net. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B7) | LED channels 9–11 | IC1 OUT9 to OUT11 alternate with three contacts on the +24V net. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B8) | LED channels 12–14 | IC1 OUT12 to OUT14 alternate with three contacts on the +24V net. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B9) | LED channels 15–17 | IC1 OUT15 to OUT17 alternate with three contacts on the +24V net. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B10) | LED channels 18–20 | IC1 OUT18 to OUT20 alternate with three contacts on the +24V net. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B11) | LED channels 21–23 | IC1 OUT21 to OUT23 alternate with three contacts on the +24V net. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B12) | Shift data input | SIN reaches IC1 with SCLK, XLAT and BLANK. The row includes +24V and GND. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B13) | Shift data output | SOUT reaches IC1 with SCLK, XLAT and BLANK. The row includes +24V and GND. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B14) | Logic supply | VCC reaches IC2 output and IC1 logic supply. |
<!-- catalogue-blocks:end -->
