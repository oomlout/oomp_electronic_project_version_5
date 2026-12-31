# Adafruit RS-232 Full Pinout Level-Shifter Breakout

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_rs_232_level_shifter_breakout_pcb_adafruit_rs_232_full_pinout_level_shifter_breakout_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **13 of 15 eligible references (86.7%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 32 other references. The PCB contains 34 footprints. The last render placed 11 component models. Check model coverage for IC1, X2. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C18 | 4 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C17 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2, R3, R4, R5 | 5 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$2, U$3 | 2 | [`mechanical_mounting_hole_3_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_3_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC1 | MAX3243AIC | SSOP28 | No supported OOMP component family could be inferred. |
| X2 | DE9-F | F09HP | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-RS-232-Level-Shifter-Breakout-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6ff8dd) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_rs_232_level_shifter_breakout_pcb_adafruit_rs_232_full_pinout_level_shifter_breakout_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [rs232](../../navigation/board_pattern/interface/rs232/README.md) / [example_0003](../board_pattern_interface_rs232/example/example_0003/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit RS 232 Full Pinout Level Shifter Breakout modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [UART](../interface_digital_uart/example/example_0238/README.md) |

[Rs232](#circuit-1) | [Rail bias](#circuit-2) | [De9](#circuit-3) | [UART header](#circuit-4) | [VCC rail bypass](#circuit-5)

<a name="circuit-1"></a>
### Rs232 · IC1 · MAX3243CAI

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Rs232 · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6ff8dd&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [rs232](../../navigation/functional_block/communication/rs232/README.md) / [max3243](../../navigation/functional_block/communication/rs232/max3243/README.md) / [example_0001](../functional_block_communication_rs232_max3243/example/example_0001/README.md) | IC1 MAX3243CAI (unmatched) · [C18 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C1 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C2 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C3 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-2"></a>
### Rail bias · 5 × 10K

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Rail bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6ff8dd&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0316](../functional_block_analog_rail_bias/example/example_0316/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B3 · Rail bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6ff8dd&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0317](../functional_block_analog_rail_bias/example/example_0317/README.md) | [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B4 · Rail bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6ff8dd&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0318](../functional_block_analog_rail_bias/example/example_0318/README.md) | [R3 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B5 · Rail bias · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6ff8dd&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0319](../functional_block_analog_rail_bias/example/example_0319/README.md) | [R4 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B6 · Rail bias · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6ff8dd&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0320](../functional_block_analog_rail_bias/example/example_0320/README.md) | [R5 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-3"></a>
### De9 · X2 · DE9-F

| Circuit and taxonomy | Components |
|---|---|
| [B7 · De9 · X2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6ff8dd&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [de9](../../navigation/functional_block/connector/de9/README.md) / [example_0001](../functional_block_connector_de9/example/example_0001/README.md) | X2 DE9-F (unmatched) |

<a name="circuit-4"></a>
### UART header · JP2 · 12 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B8 · UART header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6ff8dd&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0549](../functional_block_connector_header/example/example_0549/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [JP2 HEADER-1X1276MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |

<a name="circuit-5"></a>
### VCC rail bypass · C17 · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B9 · VCC rail bypass · C17](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6ff8dd&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0680](../functional_block_power_supply_bypass/example/example_0680/README.md) | [C17 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

T1 through T3 send DTR, TXD and RTS. R1 through R5 return CTS, RI, DSR, RXD and DCD on IC1.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

9 blocks · 71 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
