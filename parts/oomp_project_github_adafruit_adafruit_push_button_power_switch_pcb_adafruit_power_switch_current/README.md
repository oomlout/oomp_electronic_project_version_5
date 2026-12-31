# Adafruit Power Switch

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_push_button_power_switch_pcb_adafruit_power_switch_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_push_button_power_switch_pcb_adafruit_power_switch_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **8 of 12 eligible references (66.7%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 19 other references. The PCB contains 21 footprints. The last render placed 7 component models. Check model coverage for Q2, IC1, LED0, Q1, S1.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| CN1, CN2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED0 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1, R4 | 2 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R3 | 2 | [`electronic_resistor_0805_100000_ohm`](https://oom.lt/electronic_resistor_0805_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC1 | 4093DT | MC14093B-TSSOP14 | No supported OOMP component family could be inferred. |
| Q1 | 2N2222 | SOT23-BEC | Component family was inferred, but package size was not. |
| Q2 | POWER PFET | SOT23-WIDE | Component family was inferred, but package size was not. |
| S1 | 40-XX-ROUND | B3F-40XX-ROUND | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **74 DRC violations** (19 errors and 55 warnings) and **13 unconnected items**. 5 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-Push-Button-Power-Switch-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=745911) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_push_button_power_switch_pcb_adafruit_power_switch_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [power](../../navigation/board_pattern/power/README.md) / [switch](../../navigation/board_pattern/power/switch/README.md) / [example_0001](../board_pattern_power_switch/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit Power Switch modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0371/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0415/README.md) |

[Switch latch](#circuit-1) | [Shutdown](#circuit-2) | [Activity](#circuit-3) | [Power and data header](#circuit-4) | [Load switch](#circuit-5)

<a name="circuit-1"></a>
### Switch latch · IC1 · 4093DT

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Switch latch · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=745911&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switch_latch](../../navigation/functional_block/power_supply/switch_latch/README.md) / [example_0001](../functional_block_power_supply_switch_latch/example/example_0001/README.md) | IC1 4093DT (unmatched) · S1 40-XX-ROUND (unmatched) · [R2 100K](https://oom.lt/electronic_resistor_0805_100000_ohm) · [R3 100K](https://oom.lt/electronic_resistor_0805_100000_ohm) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |

<a name="circuit-2"></a>
### Shutdown · Q1 · 2N2222

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Shutdown · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=745911&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [shutdown](../../navigation/functional_block/power_supply/shutdown/README.md) / [example_0001](../functional_block_power_supply_shutdown/example/example_0001/README.md) | Q1 2N2222 (unmatched) · [R4 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |

<a name="circuit-3"></a>
### Activity · LED0 · RED

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Activity · LED0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=745911&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0157](../functional_block_indicator_activity/example/example_0157/README.md) | [LED0 RED](https://oom.lt/electronic_led_0805_red) · [R1 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |

<a name="circuit-4"></a>
### Power and data header · 2 × 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Power and data header · CN1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=745911&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0570](../functional_block_connector_header/example/example_0570/README.md)<br>CN1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [CN1 1X4-CLEANBIG](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B5 · Power and data header · CN2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=745911&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0570](../functional_block_connector_header/example/example_0570/README.md)<br>CN2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [CN2 1X4-CLEANBIG](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-5"></a>
### Load switch · Q2 · POWER PFET

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Load switch · Q2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=745911&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [load_switch](../../navigation/functional_block/power_supply/load_switch/README.md) / [example_0007](../functional_block_power_supply_load_switch/example/example_0007/README.md) | Q2 POWER PFET (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

IC1 feeds Q2 GATE and returns feedback through R2 to the S1 input. Q1 collector shares the intermediate gate output. LED0 monitors OUT. Both headers carry KILL.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

6 blocks · 44 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `+18V` | supply | 4 | B4, B5, B1, B6 | 23.68 |
| `GND` | return | 10 | B1, B4, B5, B3, B2 | 0.00 |

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->
