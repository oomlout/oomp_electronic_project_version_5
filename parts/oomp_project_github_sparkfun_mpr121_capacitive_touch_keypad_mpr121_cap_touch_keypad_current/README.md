# Hardware/MPR121-Cap-Touch-Keypad

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_mpr121_capacitive_touch_keypad_mpr121_cap_touch_keypad_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **9 of 11 eligible references (81.8%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 16 other references. The PCB contains 19 footprints. The last render placed 5 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP3, JP4, JP7, JP8 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| JP9 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1 | 1 | [`electronic_resistor_0603_75000_ohm`](https://oom.lt/electronic_resistor_0603_75000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC1 | MPR121 | QFN-20-0.4MM-V2 | No supported OOMP component family could be inferred. |
| SJ1 | SOLDERJUMPER_2WAYPASTE1&2 | SJ_3_PASTE1&2 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/MPR121_Capacitive_Touch_Keypad)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94dbeb) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_mpr121_capacitive_touch_keypad_mpr121_cap_touch_keypad_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [input](../../navigation/board_pattern/input/README.md) / [i2c](../../navigation/board_pattern/input/i2c/README.md) / [sparkfun](../../navigation/board_pattern/input/i2c/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="MPR121 Cap Touch Keypad modules">](oomp_normalized/presentation/module_square.svg)

[Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks) | [Power supply](#power-supply-blocks)

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94dbeb&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_94dbeb](../../navigation/functional_block/analog/capacitor/sparkfun/spar_94dbeb/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B2 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94dbeb&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_967bab_b5](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_967bab_b5/README.md) | [R1 75k](https://oom.lt/electronic_resistor_0603_75000_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Address bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94dbeb&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address_bias](../../navigation/functional_block/configuration/address_bias/README.md) / [sparkfun](../../navigation/functional_block/configuration/address_bias/sparkfun/README.md) / [spar_94dbeb](../../navigation/functional_block/configuration/address_bias/sparkfun/spar_94dbeb/README.md) | [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B4 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94dbeb&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [sparkfun](../../navigation/functional_block/configuration/address/sparkfun/README.md) / [spar_94dbeb](../../navigation/functional_block/configuration/address/sparkfun/spar_94dbeb/README.md) | SJ1 SOLDERJUMPER_2WAYPASTE1&amp;2 (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94dbeb&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_94dbeb](../../navigation/functional_block/connector/header/sparkfun/spar_94dbeb/README.md) | [JP9 M05PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Touch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94dbeb&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [touch](../../navigation/functional_block/input/touch/README.md) / [sparkfun](../../navigation/functional_block/input/touch/sparkfun/README.md) / [spar_94dbeb](../../navigation/functional_block/input/touch/sparkfun/spar_94dbeb/README.md) | IC1 MPR121 (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94dbeb&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_1b639e](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_1b639e/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

7 blocks · 36 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
