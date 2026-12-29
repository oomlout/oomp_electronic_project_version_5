# Adafruit Infrared IR Remote Receiver

[OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## Component matching

OOMP matched **11 of 14 eligible references (78.6%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 33 other references. The PCB contains 37 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_33000_ohm`](https://oom.lt/electronic_resistor_0603_33000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| SW1 | 1 | [`electronic_switch_slide_surface_mount_spdt_alps_alpine_ssss811101`](https://oom.lt/electronic_switch_slide_surface_mount_spdt_alps_alpine_ssss811101) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| U$1, U$8 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| O1 | IRM-H6XXT | IRM-H6XXT | No supported OOMP component family could be inferred. |
| O2 | IRM-V5 | IRM-V5 | No supported OOMP component family could be inferred. |
| X4 | JST PH 3 | JSTPH3 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Infrared-IR-Remote-Receiver-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=663666) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_infrared_ir_remote_receiver_pcb_adafruit_infrared_ir_remote_receiver_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [infrared](../../navigation/board_pattern/interface/infrared/README.md) / [example_0002](../board_pattern_interface_infrared/example/example_0002/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit Infrared IR Remote Receiver modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0328/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0365/README.md) |

[RC filter](#circuit-1) | [Indicator](#circuit-2) | [Activity](#circuit-3) | [Switch](#circuit-4) | [Infrared](#circuit-5) | [Power and data header](#circuit-6) | [Power and data · JST PH](#circuit-7)

<a name="circuit-1"></a>
### RC filter · R4 · 100

| Circuit and taxonomy | Components |
|---|---|
| [B1 · RC filter · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=663666&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [rc_filter](../../navigation/functional_block/power_supply/rc_filter/README.md) / [example_0002](../functional_block_power_supply_rc_filter/example/example_0002/README.md) | [R4 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-2"></a>
### Indicator · D2 · GREEN

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=663666&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0103](../functional_block_indicator_status_power/example/example_0103/README.md) | [D2 GREEN](https://oom.lt/electronic_led_0603_green) · [R3 33K](https://oom.lt/electronic_resistor_0603_33000_ohm) · SJ1 SOLDERJUMPER_CLOSED (unmatched) |

<a name="circuit-3"></a>
### Activity · D1 · RED

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Activity · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=663666&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0142](../functional_block_indicator_activity/example/example_0142/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · SJ2 SOLDERJUMPER_CLOSED (unmatched) |

<a name="circuit-4"></a>
### Switch · SW1 · SPDT Slide

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Switch · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=663666&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [switch](../../navigation/functional_block/analog/switch/README.md) / [spdt](../../navigation/functional_block/analog/switch/spdt/README.md) / [example_0001](../functional_block_analog_switch_spdt/example/example_0001/README.md) | [SW1 SPDT Slide](https://oom.lt/electronic_switch_slide_surface_mount_spdt_alps_alpine_ssss811101) |

<a name="circuit-5"></a>
### Infrared · IRM-H6XXT · IRM-V5

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Infrared · O1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=663666&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [infrared](../../navigation/functional_block/communication/infrared/README.md) / [receiver](../../navigation/functional_block/communication/infrared/receiver/README.md) / [example_0001](../functional_block_communication_infrared_receiver/example/example_0001/README.md) | O1 IRM-H6XXT (unmatched) |
| [B6 · Infrared · O2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=663666&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [infrared](../../navigation/functional_block/communication/infrared/README.md) / [receiver](../../navigation/functional_block/communication/infrared/receiver/README.md) / [example_0002](../functional_block_communication_infrared_receiver/example/example_0002/README.md) | O2 IRM-V5 (unmatched) |

<a name="circuit-6"></a>
### Power and data header · 3 pads · 2.54 mm · 5 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Power and data header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=663666&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0677](../functional_block_connector_header/example/example_0677/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP1 0.1" Header](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B8 · Power and data header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=663666&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0524](../functional_block_connector_header/example/example_0524/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP3 HEADER-1X570MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |

<a name="circuit-7"></a>
### Power and data · JST PH · X4 · 3 pads · 2 mm

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Power and data · JST PH · X4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=663666&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [example_0029](../functional_block_connector_jst/example/example_0029/README.md)<br>X4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [jst](../../navigation/functional_block/connector/power_and_data/jst/README.md) / [ph](../../navigation/functional_block/connector/power_and_data/jst/ph/README.md) / [2_mm](../../navigation/functional_block/connector/power_and_data/jst/ph/2_mm/README.md) | X4 JST PH 3 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

O1 is H6XXT on OUTV and O2 is V5 on OUTH. Preserve the crossed naming. SW1 selects SIGNAL. SJ2 can add D1.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

9 blocks · 40 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B7) | IR output | Pin 1 takes the selected SW1 output. VIN and GND also reach X4. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B8) | IR selection | OUTH comes from O2 and OUTV from O1. SIGNAL is the SW1 common. Check switch position. |
<!-- catalogue-blocks:end -->
