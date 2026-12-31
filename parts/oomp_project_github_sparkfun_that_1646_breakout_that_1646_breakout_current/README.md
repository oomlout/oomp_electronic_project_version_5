# Hardware/THAT_1646_Breakout

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sparkfun_that_1646_breakout_that_1646_breakout_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Front pin labels | Back pin labels |
| :---: | :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) | ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **12 of 20 eligible references (60.0%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 25 other references. The PCB contains 30 footprints. The last render placed 5 component models. Check model coverage for C4, L2, J8, J2, D2, L1, J4, IC1, J7, J5, C3, J6, D1, J3, J9.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C5, C6 | 2 | [`electronic_capacitor_0603_100_pico_farad`](https://oom.lt/electronic_capacitor_0603_100_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J2, J3, J4, J5, J7, J8, J9 | 7 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C3 | 10uf NP | PANASONIC_D | Component family was inferred, but package size was not. |
| C4 | 10uf NP | PANASONIC_D | Component family was inferred, but package size was not. |
| D1 | BAV99 | SOT23-3 | Component family was inferred, but package size was not. |
| D2 | BAV99 | SOT23-3 | Component family was inferred, but package size was not. |
| IC1 | THAT1646 | SO08 | No supported OOMP component family could be inferred. |
| J6 | OUTPUT | AUDIO_JACK_0.25__TRS_PTH_RA | No supported OOMP component family could be inferred. |
| L1 | 27uH | 0603 | The exact normalized component is not present in the OOMP parts directory. |
| L2 | 27uH | 0603 | The exact normalized component is not present in the OOMP parts directory. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/THAT_1646_Breakout)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3c157b) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_that_1646_breakout_that_1646_breakout_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [audio](../../navigation/board_pattern/audio/README.md) / [example_0014](../board_pattern_audio/example/example_0014/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="THAT 1646 Breakout modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0221/README.md) |

[Amplifier](#circuit-1) | [Output filter](#circuit-2) | [Shield link](#circuit-3) | [Audio](#circuit-4) | [Driver input header](#circuit-5) | [Sleeve return header](#circuit-6)

<a name="circuit-1"></a>
### Amplifier · IC1 · THAT1646

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Amplifier · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3c157b&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [amplifier](../../navigation/functional_block/audio/amplifier/README.md) / [that1646](../../navigation/functional_block/audio/amplifier/that1646/README.md) / [example_0001](../functional_block_audio_amplifier_that1646/example/example_0001/README.md)<br>↳ Local bypass · C1 0.1uF · VCC to GND | IC1 THAT1646 (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · C3 10uf NP (unmatched) · C4 10uf NP (unmatched) |

<a name="circuit-2"></a>
### Output filter · 2 × 27uH

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Output filter · L2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3c157b&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [output_filter](../../navigation/functional_block/audio/output_filter/README.md) / [example_0025](../functional_block_audio_output_filter/example/example_0025/README.md) | L2 27uH (unmatched) · D1 BAV99 (unmatched) · [C5 100pF](https://oom.lt/electronic_capacitor_0603_100_pico_farad) |
| [B3 · Output filter · L1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3c157b&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [output_filter](../../navigation/functional_block/audio/output_filter/README.md) / [example_0026](../functional_block_audio_output_filter/example/example_0026/README.md) | L1 27uH (unmatched) · D2 BAV99 (unmatched) · [C6 100pF](https://oom.lt/electronic_capacitor_0603_100_pico_farad) |

<a name="circuit-3"></a>
### Shield link · JP1 · GND-JOIN

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Shield link · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3c157b&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [shield_link](../../navigation/functional_block/configuration/shield_link/README.md) / [example_0001](../functional_block_configuration_shield_link/example/example_0001/README.md) | JP1 GND-JOIN (unmatched) |

<a name="circuit-4"></a>
### Audio · J6 · OUTPUT

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Audio · J6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3c157b&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [audio](../../navigation/functional_block/connector/audio/README.md) / [example_0035](../functional_block_connector_audio/example/example_0035/README.md) | J6 OUTPUT (unmatched) |

<a name="circuit-5"></a>
### Driver input header · J1 · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Driver input header · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3c157b&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1678](../functional_block_connector_header/example/example_1678/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [J1 1x4](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-6"></a>
### Sleeve return header · 7 × 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Sleeve return header · J9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3c157b&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1683](../functional_block_connector_header/example/example_1683/README.md)<br>J9 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) | [J9 Chassis](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B8 · Ring output header · J8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3c157b&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1684](../functional_block_connector_header/example/example_1684/README.md)<br>J8 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) | [J8 R](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B9 · Ring normal header · J5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3c157b&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1685](../functional_block_connector_header/example/example_1685/README.md)<br>J5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) | [J5 RN](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B10 · Sleeve return header · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3c157b&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1679](../functional_block_connector_header/example/example_1679/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) | [J3 S](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B11 · Earth normal header · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3c157b&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1680](../functional_block_connector_header/example/example_1680/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) | [J2 SN](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B12 · Tip output header · J7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3c157b&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1681](../functional_block_connector_header/example/example_1681/README.md)<br>J7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) | [J7 T](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B13 · Tip normal header · J4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3c157b&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1682](../functional_block_connector_header/example/example_1682/README.md)<br>J4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) | [J4 TN](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

C3 and C4 couple sense to output. JP1 links GND-ISO and GND conditionally. Jack normals are separate terminals.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

13 blocks · 49 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B6) | Driver input | Pin 4 feeds IC1 IN. Pins 1 to 3 are GND, VNEG and VCC. |
| [J9](oomp_normalized/presentation/functional_blocks.html#B7) | Sleeve return | J6 EARTH uses GND-ISO. JP1 can tie this to circuit ground. |
| [J8](oomp_normalized/presentation/functional_blocks.html#B8) | Ring output | J6 RING receives one balanced leg through L1. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B9) | Ring normal | J6 RING-NORM contact. Jack state determines the connection. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B10) | Sleeve return | J6 EARTH uses GND-ISO. JP1 can tie this to circuit ground. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B11) | Earth normal | J6 EARTH-NORM contact. Jack state determines the connection. |
| [J7](oomp_normalized/presentation/functional_blocks.html#B12) | Tip output | J6 TIP receives one balanced leg through L2. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B13) | Tip normal | J6 TIP-NORM contact. Jack state determines the connection. |
<!-- catalogue-blocks:end -->
