# Hardware/MPR121-Cap-Touch-Keypad

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sparkfun_mpr121_capacitive_touch_keypad_mpr121_cap_touch_keypad_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Back pin labels |
| :---: |
| ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **10 of 10 eligible references (100.0%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 17 other references. The PCB contains 19 footprints. The last render placed 5 component models. Check model coverage for SJ1, IC1. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| IC1 | 1 | [`electronic_ic_capacitive_touch_controller_12_channel_qfn_20_3x3_mm_nxp_mpr121qr2`](https://oom.lt/electronic_ic_capacitive_touch_controller_12_channel_qfn_20_3x3_mm_nxp_mpr121qr2) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |
| JP3, JP4, JP7, JP8 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| JP9 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1 | 1 | [`electronic_resistor_0603_75000_ohm`](https://oom.lt/electronic_resistor_0603_75000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

Every eligible reference has an accepted OOMP match.

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/MPR121_Capacitive_Touch_Keypad)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94dbeb) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_mpr121_capacitive_touch_keypad_mpr121_cap_touch_keypad_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [input](../../navigation/board_pattern/input/README.md) / [keypad](../../navigation/board_pattern/input/keypad/README.md) / [example_0006](../board_pattern_input_keypad/example/example_0006/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="MPR121 Cap Touch Keypad modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0601/README.md) |

[Capacitor](#circuit-1) | [Rail bias](#circuit-2) | [Address bias](#circuit-3) | [Address](#circuit-4) | [I²C header](#circuit-5) | [Touch](#circuit-6) | [VCC rail bypass](#circuit-7)

<a name="circuit-1"></a>
### Capacitor · C1 · 0.1uF

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Capacitor · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94dbeb&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1397](../functional_block_analog_capacitor/example/example_1397/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-2"></a>
### Rail bias · R1 · 75k

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Rail bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94dbeb&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1609](../functional_block_analog_rail_bias/example/example_1609/README.md) | [R1 75k](https://oom.lt/electronic_resistor_0603_75000_ohm) |

<a name="circuit-3"></a>
### Address bias · R2 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Address bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94dbeb&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address_bias](../../navigation/functional_block/configuration/address_bias/README.md) / [example_0072](../functional_block_configuration_address_bias/example/example_0072/README.md) | [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-4"></a>
### Address · SJ1 · SOLDERJUMPER_2WAYPASTE1&amp;2

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Address · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94dbeb&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0219](../functional_block_configuration_address/example/example_0219/README.md) | SJ1 SOLDERJUMPER_2WAYPASTE1&amp;2 (unmatched) |

<a name="circuit-5"></a>
### I²C header · JP9 · 5 pads · 2.54 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · I²C header · JP9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94dbeb&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2373](../functional_block_connector_header/example/example_2373/README.md)<br>JP9 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [JP9 M05PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |

<a name="circuit-6"></a>
### Touch · IC1 · MPR121

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Touch · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94dbeb&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [touch](../../navigation/functional_block/input/touch/README.md) / [example_0011](../functional_block_input_touch/example/example_0011/README.md) | [IC1 MPR121](https://oom.lt/electronic_ic_capacitive_touch_controller_12_channel_qfn_20_3x3_mm_nxp_mpr121qr2) |

<a name="circuit-7"></a>
### VCC rail bypass · C2 · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · VCC rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94dbeb&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0982](../functional_block_power_supply_bypass/example/example_0982/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

7 blocks · 36 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
