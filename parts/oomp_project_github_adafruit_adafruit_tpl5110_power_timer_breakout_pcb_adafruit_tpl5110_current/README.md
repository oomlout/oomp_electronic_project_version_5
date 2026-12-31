# Adafruit TPL5110

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_tpl5110_power_timer_breakout_pcb_adafruit_tpl5110_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_tpl5110_power_timer_breakout_pcb_adafruit_tpl5110_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **8 of 11 eligible references (72.7%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 16 other references. The PCB contains 17 footprints. The last render placed 4 component models. Check model coverage for D1, VR1, U2, SW1, Q1. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | [`electronic_led_0805_green`](https://oom.lt/electronic_led_0805_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1 | 1 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2 | 1 | [`electronic_resistor_0805_1000000_ohm`](https://oom.lt/electronic_resistor_0805_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| SW1 | 1 | [`electronic_switch_tactile_surface_mount_panasonic_evq_q2k02w`](https://oom.lt/electronic_switch_tactile_surface_mount_panasonic_evq_q2k02w) | EVQ-Q2 contact map consistent, probable geometry. Representative family only. | unmatched |
| U$7, U$8 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| Q1 | DMG3415 | SOT23-WIDE | Component family was inferred, but package size was not. |
| U2 | TPL5110 | SOT23-6 | No supported OOMP component family could be inferred. |
| VR1 | 200k | TRIMPOT_BOURNS_TC33X-2 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **51 DRC violations** (20 errors and 31 warnings) and **2 unconnected items**. 5 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-TPL5110-Power-Timer-Breakout-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=adfaa1) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_tpl5110_power_timer_breakout_pcb_adafruit_tpl5110_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [clock](../../navigation/board_pattern/clock/README.md) / [timer](../../navigation/board_pattern/clock/timer/README.md) / [example_0004](../board_pattern_clock_timer/example/example_0004/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit TPL5110 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0564/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0629/README.md) |

[Activity](#circuit-1) | [Rail bias](#circuit-2) | [Transistor](#circuit-3) | [Trimmer](#circuit-4) | [Timer](#circuit-5) | [Strap](#circuit-6) | [Power and data header](#circuit-7) | [Switch](#circuit-8) | [VDD rail bypass](#circuit-9)

<a name="circuit-1"></a>
### Activity · D1 · GREEN

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Activity · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=adfaa1&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0249](../functional_block_indicator_activity/example/example_0249/README.md) | [D1 GREEN](https://oom.lt/electronic_led_0805_green) · [R1 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) · SJ2 SOLDERJUMPERCLOSED (unmatched) |

<a name="circuit-2"></a>
### Rail bias · R2 · 1M

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Rail bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=adfaa1&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0494](../functional_block_analog_rail_bias/example/example_0494/README.md) | [R2 1M](https://oom.lt/electronic_resistor_0805_1000000_ohm) |

<a name="circuit-3"></a>
### Transistor · Q1 · DMG3415

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Transistor · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=adfaa1&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [example_0063](../functional_block_analog_transistor/example/example_0063/README.md) | Q1 DMG3415 (unmatched) |

<a name="circuit-4"></a>
### Trimmer · VR1 · 200k

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Trimmer · VR1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=adfaa1&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [trimmer](../../navigation/functional_block/analog/trimmer/README.md) / [example_0004](../functional_block_analog_trimmer/example/example_0004/README.md) | VR1 200k (unmatched) |

<a name="circuit-5"></a>
### Timer · U2 · TPL5110

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Timer · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=adfaa1&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [timer](../../navigation/functional_block/clock/timer/README.md) / [example_0001](../functional_block_clock_timer/example/example_0001/README.md) | U2 TPL5110 (unmatched) |

<a name="circuit-6"></a>
### Strap · SJ1 · SOLDERJUMPERCLOSED

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Strap · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=adfaa1&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0297](../functional_block_configuration_strap/example/example_0297/README.md) | SJ1 SOLDERJUMPERCLOSED (unmatched) |

<a name="circuit-7"></a>
### Power and data header · JP1 · 5 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Power and data header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=adfaa1&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0881](../functional_block_connector_header/example/example_0881/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP1 HEADER-1X570MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |

<a name="circuit-8"></a>
### Switch · SW1 · EVQQ

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Switch · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=adfaa1&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0286](../functional_block_input_switch/example/example_0286/README.md) | [SW1 EVQQ](https://oom.lt/electronic_switch_tactile_surface_mount_panasonic_evq_q2k02w) |

<a name="circuit-9"></a>
### VDD rail bypass · C1 · 1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B9 · VDD rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=adfaa1&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0617](../functional_block_power_supply_bypass/example/example_0617/README.md) | [C1 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Board text and schematic value support TPL5110. Library symbol differs. Verify fitted identity.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

9 blocks · 33 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
