# Adafruit TMC2209 Stepper Motor Driver

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_tmc2209_breakout_pcb_adafruit_tmc2209_stepper_motor_driver_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **21 of 24 eligible references (87.5%)**. Those matches cover 13 distinct catalogue entries. The matcher excluded 58 other references. The PCB contains 52 footprints. The last render placed 13 component models. Check model coverage for X1, R5, R2, VR1, R1, D1, C4. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_22_nano_farad`](https://oom.lt/electronic_capacitor_0603_22_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C6 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3, C5, C7, C8 | 4 | [`electronic_capacitor_0603_220_nano_farad`](https://oom.lt/electronic_capacitor_0603_220_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| D2 | 1 | [`electronic_led_0603_yellow`](https://oom.lt/electronic_led_0603_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D3 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2 | 2 | [`electronic_resistor_0603_0_05_ohm`](https://oom.lt/electronic_resistor_0603_0_05_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | unmatched |
| R3 | 1 | [`electronic_resistor_0603_20000_ohm`](https://oom.lt/electronic_resistor_0603_20000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4 | 1 | [`electronic_resistor_0603_33000_ohm`](https://oom.lt/electronic_resistor_0603_33000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5 | 1 | [`electronic_resistor_array_4_x_0603_convex_20000_ohm_8_pin`](https://oom.lt/electronic_resistor_array_4_x_0603_convex_20000_ohm_8_pin) | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | unmatched |
| U$18, U$22, U$26, U$27 | 4 | [`mechanical_mounting_hole_2_2_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_2_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C4 | 22uF/50V | PANASONIC_C | Component family was inferred, but package size was not. |
| VR1 | 10K | RTRIM3314J | No supported OOMP component family could be inferred. |
| X1 | TMC2209_QFN | QFN28_5MM_MICROCHIP | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-TMC2209-Breakout-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8fbb61) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_tmc2209_breakout_pcb_adafruit_tmc2209_stepper_motor_driver_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [drive](../../navigation/board_pattern/drive/README.md) / [stepper](../../navigation/board_pattern/drive/stepper/README.md) / [example_0007](../board_pattern_drive_stepper/example/example_0007/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit TMC2209 Stepper Motor Driver modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Indicator LED](../component_role_indicator_led/example/example_0518/README.md) |

[Trimmer](#circuit-1) | [Activity](#circuit-2) | [Motor](#circuit-3) | [Capacitor](#circuit-4) | [Current sense](#circuit-5) | [Rail bias](#circuit-6) | [Strap](#circuit-7) | [UART header](#circuit-8) | [Terminal](#circuit-9) | [VDD rail bypass](#circuit-10) | [Charge pump](#circuit-11) | [Flying capacitor](#circuit-12)

<a name="circuit-1"></a>
### Trimmer · VR1 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Trimmer · VR1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8fbb61&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [trimmer](../../navigation/functional_block/analog/trimmer/README.md) / [example_0002](../functional_block_analog_trimmer/example/example_0002/README.md) | VR1 10K (unmatched) · [R4 33K](https://oom.lt/electronic_resistor_0603_33000_ohm) |

<a name="circuit-2"></a>
### Activity · D1 · RED

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Activity · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8fbb61&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0211](../functional_block_indicator_activity/example/example_0211/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [D2 YELLOW](https://oom.lt/electronic_led_0603_yellow) · [D3 GREEN](https://oom.lt/electronic_led_0603_green) · [R5 20K Pack](https://oom.lt/electronic_resistor_array_4_x_0603_convex_20000_ohm_8_pin) |

<a name="circuit-3"></a>
### Motor · X1 · TMC2209_QFN

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Motor · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8fbb61&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [motor](../../navigation/functional_block/drive/motor/README.md) / [tmc2209](../../navigation/functional_block/drive/motor/tmc2209/README.md) / [example_0001](../functional_block_drive_motor_tmc2209/example/example_0001/README.md) | X1 TMC2209_QFN (unmatched) · [C6 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-4"></a>
### Capacitor · 2 × 0.22uF/50V · 22uF/50V

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Capacitor · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8fbb61&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0584](../functional_block_analog_capacitor/example/example_0584/README.md) | [C5 0.22uF/50V](https://oom.lt/electronic_capacitor_0603_220_nano_farad) |
| [B5 · Capacitor · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8fbb61&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0584](../functional_block_analog_capacitor/example/example_0584/README.md) | [C8 0.22uF/50V](https://oom.lt/electronic_capacitor_0603_220_nano_farad) |
| [B6 · Capacitor · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8fbb61&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0585](../functional_block_analog_capacitor/example/example_0585/README.md) | C4 22uF/50V (unmatched) |

<a name="circuit-5"></a>
### Current sense · 2 × 0.05Ω/0.25W

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Current sense · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8fbb61&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [current_sense](../../navigation/functional_block/analog/current_sense/README.md) / [example_0003](../functional_block_analog_current_sense/example/example_0003/README.md) | [R1 0.05Ω/0.25W](https://oom.lt/electronic_resistor_0603_0_05_ohm) |
| [B8 · Current sense · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8fbb61&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [current_sense](../../navigation/functional_block/analog/current_sense/README.md) / [example_0004](../functional_block_analog_current_sense/example/example_0004/README.md) | [R2 0.05Ω/0.25W](https://oom.lt/electronic_resistor_0603_0_05_ohm) |

<a name="circuit-6"></a>
### Rail bias · R3 · 20K

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Rail bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8fbb61&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0707](../functional_block_analog_rail_bias/example/example_0707/README.md) | [R3 20K](https://oom.lt/electronic_resistor_0603_20000_ohm) |

<a name="circuit-7"></a>
### Strap · SJ1 · SOLDERJUMPER

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Strap · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8fbb61&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0213](../functional_block_configuration_strap/example/example_0213/README.md) | SJ1 SOLDERJUMPER (unmatched) |

<a name="circuit-8"></a>
### UART header · JP4 · 10 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B11 · UART header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8fbb61&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0710](../functional_block_connector_header/example/example_0710/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [JP4 HEADER-1X1070MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |

<a name="circuit-9"></a>
### Terminal · JP1 · 6-pin 2.54 Terminal

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Terminal · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8fbb61&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0144](../functional_block_connector_terminal/example/example_0144/README.md) | [JP1 6-pin 2.54 Terminal](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-10"></a>
### VDD rail bypass · 0.22uF/50V · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B13 · VDD rail bypass · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8fbb61&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0794](../functional_block_power_supply_bypass/example/example_0794/README.md) | [C3 0.22uF/50V](https://oom.lt/electronic_capacitor_0603_220_nano_farad) |
| [B14 · VDD rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8fbb61&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0795](../functional_block_power_supply_bypass/example/example_0795/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-11"></a>
### Charge pump · C7 · 0.22uF/50V

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Charge pump · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8fbb61&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [charge_pump](../../navigation/functional_block/power_supply/charge_pump/README.md) / [example_0010](../functional_block_power_supply_charge_pump/example/example_0010/README.md) | [C7 0.22uF/50V](https://oom.lt/electronic_capacitor_0603_220_nano_farad) |

<a name="circuit-12"></a>
### Flying capacitor · C1 · 22nF/50V

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Flying capacitor · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8fbb61&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [flying_capacitor](../../navigation/functional_block/power_supply/flying_capacitor/README.md) / [example_0003](../functional_block_power_supply_flying_capacitor/example/example_0003/README.md) | [C1 22nF/50V](https://oom.lt/electronic_capacitor_0603_22_nano_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

X1 uses VMOTOR for VS and VDD for VCCIO. The 5VOUT pin feeds the reference trimmer via R4. SJ1 selects SPREAD. The two output pairs reach JP1.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

16 blocks · 88 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP4](oomp_normalized/presentation/functional_blocks.html#B11) | Stepper control and UART | STEP, DIR, MS1, MS2 and ENABLE reach X1. PDN/UART is a single shared line. DIAG and INDEX are distinct. |
<!-- catalogue-blocks:end -->
