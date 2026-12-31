# Adafruit A4988 Breakout

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_a4988_breakout_pcb_adafruit_a4988_breakout_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **25 of 28 eligible references (89.3%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 36 other references. The PCB contains 34 footprints. The last render placed 17 component models. Check model coverage for VR1, R5, R9, C4, R2, R1, U1. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3, C5, C7, C8 | 5 | [`electronic_capacitor_0603_220_nano_farad`](https://oom.lt/electronic_capacitor_0603_220_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D2 | 1 | [`electronic_led_0603_yellow`](https://oom.lt/electronic_led_0603_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D3 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2 | 2 | [`electronic_resistor_0603_0_05_ohm`](https://oom.lt/electronic_resistor_0603_0_05_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | unmatched |
| R3, R6, R7, R8, R10 | 5 | [`electronic_resistor_0603_20000_ohm`](https://oom.lt/electronic_resistor_0603_20000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4 | 1 | [`electronic_resistor_0603_33000_ohm`](https://oom.lt/electronic_resistor_0603_33000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5, R9 | 2 | [`electronic_resistor_array_4_x_0603_convex_20000_ohm_8_pin`](https://oom.lt/electronic_resistor_array_4_x_0603_convex_20000_ohm_8_pin) | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | unmatched |
| U$18, U$22, U$26, U$27 | 4 | [`mechanical_mounting_hole_2_2_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_2_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C4 | 22uF/50V | PANASONIC_C | Component family was inferred, but package size was not. |
| U1 | A4988QFN | QFN28_5MM | No supported OOMP component family could be inferred. |
| VR1 | 10K | RTRIM3314J | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-A4988-Breakout-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f91a07) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_a4988_breakout_pcb_adafruit_a4988_breakout_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [drive](../../navigation/board_pattern/drive/README.md) / [stepper](../../navigation/board_pattern/drive/stepper/README.md) / [example_0009](../board_pattern_drive_stepper/example/example_0009/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit A4988 Breakout modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Indicator LED](../component_role_indicator_led/example/example_0901/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0894/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Motor](#circuit-1) | [Current select](#circuit-2) | [Activity](#circuit-3) | [Resistor network](#circuit-4) | [Capacitor](#circuit-5) | [Rail bias](#circuit-6) | [Mode](#circuit-7) | [Stepper controls header](#circuit-8) | [Terminal](#circuit-9) | [VDD rail bypass](#circuit-10)

<a name="circuit-1"></a>
### Motor · U1 · A4988QFN

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Motor · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f91a07&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [motor](../../navigation/functional_block/drive/motor/README.md) / [a4988](../../navigation/functional_block/drive/motor/a4988/README.md) / [example_0001](../functional_block_drive_motor_a4988/example/example_0001/README.md)<br>↳ Local bypass · C3 0.22uF/50V · VDD to GND (inferred, 3.01 mm) | U1 A4988QFN (unmatched) · [R2 0.05Ω/0.25W](https://oom.lt/electronic_resistor_0603_0_05_ohm) · [R1 0.05Ω/0.25W](https://oom.lt/electronic_resistor_0603_0_05_ohm) · [C1 0.22uF/50V](https://oom.lt/electronic_capacitor_0603_220_nano_farad) · [C7 0.22uF/50V](https://oom.lt/electronic_capacitor_0603_220_nano_farad) · [C8 0.22uF/50V](https://oom.lt/electronic_capacitor_0603_220_nano_farad) |
| [B15 · Local bypass for U1 (inferred) · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f91a07&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0794](../functional_block_power_supply_bypass/example/example_0794/README.md) | [C3 0.22uF/50V](https://oom.lt/electronic_capacitor_0603_220_nano_farad) |

<a name="circuit-2"></a>
### Current select · VR1 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Current select · VR1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f91a07&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [current_select](../../navigation/functional_block/configuration/current_select/README.md) / [example_0002](../functional_block_configuration_current_select/example/example_0002/README.md) | VR1 10K (unmatched) · [R4 33K](https://oom.lt/electronic_resistor_0603_33000_ohm) |

<a name="circuit-3"></a>
### Activity · D1 · RED

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Activity · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f91a07&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0340](../functional_block_indicator_activity/example/example_0340/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [D3 GREEN](https://oom.lt/electronic_led_0603_green) · [D2 YELLOW](https://oom.lt/electronic_led_0603_yellow) · [R5 20K Pack](https://oom.lt/electronic_resistor_array_4_x_0603_convex_20000_ohm_8_pin) |

<a name="circuit-4"></a>
### Resistor network · R9 · 20K Pack

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Resistor network · R9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f91a07&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0298](../functional_block_configuration_resistor_network/example/example_0298/README.md) | [R9 20K Pack](https://oom.lt/electronic_resistor_array_4_x_0603_convex_20000_ohm_8_pin) |

<a name="circuit-5"></a>
### Capacitor · 0.22uF/50V · 22uF/50V

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Capacitor · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f91a07&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0584](../functional_block_analog_capacitor/example/example_0584/README.md) | [C5 0.22uF/50V](https://oom.lt/electronic_capacitor_0603_220_nano_farad) |
| [B6 · Capacitor · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f91a07&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0585](../functional_block_analog_capacitor/example/example_0585/README.md) | C4 22uF/50V (unmatched) |

<a name="circuit-6"></a>
### Rail bias · 5 × 20K

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Rail bias · R10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f91a07&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0704](../functional_block_analog_rail_bias/example/example_0704/README.md) | [R10 20K](https://oom.lt/electronic_resistor_0603_20000_ohm) |
| [B8 · Rail bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f91a07&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0707](../functional_block_analog_rail_bias/example/example_0707/README.md) | [R3 20K](https://oom.lt/electronic_resistor_0603_20000_ohm) |
| [B9 · Rail bias · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f91a07&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0708](../functional_block_analog_rail_bias/example/example_0708/README.md) | [R6 20K](https://oom.lt/electronic_resistor_0603_20000_ohm) |
| [B10 · Rail bias · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f91a07&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0705](../functional_block_analog_rail_bias/example/example_0705/README.md) | [R7 20K](https://oom.lt/electronic_resistor_0603_20000_ohm) |
| [B11 · Rail bias · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f91a07&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0706](../functional_block_analog_rail_bias/example/example_0706/README.md) | [R8 20K](https://oom.lt/electronic_resistor_0603_20000_ohm) |

<a name="circuit-7"></a>
### Mode · ROSC0 · SOLDERJUMPER_2WAY

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Mode · ROSC0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f91a07&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [mode](../../navigation/functional_block/configuration/mode/README.md) / [example_0043](../functional_block_configuration_mode/example/example_0043/README.md) | ROSC0 SOLDERJUMPER_2WAY (unmatched) |

<a name="circuit-8"></a>
### Stepper controls header · JP4 · 10 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Stepper controls header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f91a07&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1246](../functional_block_connector_header/example/example_1246/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP4 HEADER-1X1070MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |

<a name="circuit-9"></a>
### Terminal · JP1 · 6-pin 2.54 Terminal

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Terminal · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f91a07&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0144](../functional_block_connector_terminal/example/example_0144/README.md) | [JP1 6-pin 2.54 Terminal](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-10"></a>
### VDD rail bypass · C2 · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B16 · VDD rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f91a07&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0795](../functional_block_power_supply_bypass/example/example_0795/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1 order 1B, 1A, 2A, 2B, GND, VMOTOR. R5 serves three LED paths on DIR and STEP. ROSC0 links ROSC to either rail. Setting unknown.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

16 blocks · 99 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP4](oomp_normalized/presentation/functional_blocks.html#B13) | Stepper controls | DIR, STEP, MS1–3, RESET, SLEEP and ENABLE reach U1 with VDD and GND. VMOTOR is separate on JP1. |
<!-- catalogue-blocks:end -->
