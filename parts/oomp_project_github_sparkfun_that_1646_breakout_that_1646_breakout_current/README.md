# Hardware/THAT_1646_Breakout

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_that_1646_breakout_that_1646_breakout_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **12 of 20 eligible references (60.0%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 25 other references. The PCB contains 30 footprints. The last render placed 5 component models.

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

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [audio](../../navigation/board_pattern/audio/README.md) / [sparkfun](../../navigation/board_pattern/audio/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="THAT 1646 Breakout modules">](oomp_normalized/presentation/module_square.svg)

[Audio](#audio-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks)

### Audio blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Balanced driver](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3c157b&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [amplifier](../../navigation/functional_block/audio/amplifier/README.md) / [that1646](../../navigation/functional_block/audio/amplifier/that1646/README.md) / [sparkfun](../../navigation/functional_block/audio/amplifier/that1646/sparkfun/README.md) / [spar_3c157b](../../navigation/functional_block/audio/amplifier/that1646/sparkfun/spar_3c157b/README.md) | IC1 THAT1646 (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · C3 10uf NP (unmatched) · C4 10uf NP (unmatched) |
| [B2 · Tip filter](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3c157b&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [output_filter](../../navigation/functional_block/audio/output_filter/README.md) / [sparkfun](../../navigation/functional_block/audio/output_filter/sparkfun/README.md) / [spar_3c157b](../../navigation/functional_block/audio/output_filter/sparkfun/spar_3c157b/README.md) | [L2 27uH](https://oom.lt/electronic_inductor_0603_27_micro_henry) (candidate) · D1 BAV99 (unmatched) · [C5 100pF](https://oom.lt/electronic_capacitor_0603_100_pico_farad) |
| [B3 · Ring filter](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3c157b&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [output_filter](../../navigation/functional_block/audio/output_filter/README.md) / [sparkfun](../../navigation/functional_block/audio/output_filter/sparkfun/README.md) / [spar_3c157b_b3](../../navigation/functional_block/audio/output_filter/sparkfun/spar_3c157b_b3/README.md) | [L1 27uH](https://oom.lt/electronic_inductor_0603_27_micro_henry) (candidate) · D2 BAV99 (unmatched) · [C6 100pF](https://oom.lt/electronic_capacitor_0603_100_pico_farad) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Shield link](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3c157b&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [shield_link](../../navigation/functional_block/configuration/shield_link/README.md) / [sparkfun](../../navigation/functional_block/configuration/shield_link/sparkfun/README.md) / [spar_3c157b](../../navigation/functional_block/configuration/shield_link/sparkfun/spar_3c157b/README.md) | JP1 GND-JOIN (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Audio](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3c157b&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [audio](../../navigation/functional_block/connector/audio/README.md) / [sparkfun](../../navigation/functional_block/connector/audio/sparkfun/README.md) / [spar_3c157b](../../navigation/functional_block/connector/audio/sparkfun/spar_3c157b/README.md) | J6 OUTPUT (unmatched) |
| [B6 · Driver input](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3c157b&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_3c157b](../../navigation/functional_block/connector/header/sparkfun/spar_3c157b/README.md) | [J1 1x4](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B7 · Sleeve return](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3c157b&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_3c157b_b7](../../navigation/functional_block/connector/header/sparkfun/spar_3c157b_b7/README.md) | [J9 Chassis](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B8 · Ring output](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3c157b&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_3c157b_b8](../../navigation/functional_block/connector/header/sparkfun/spar_3c157b_b8/README.md) | [J8 R](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B9 · Ring normal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3c157b&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_3c157b_b9](../../navigation/functional_block/connector/header/sparkfun/spar_3c157b_b9/README.md) | [J5 RN](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B10 · Sleeve return](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3c157b&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_3c157b_b10](../../navigation/functional_block/connector/header/sparkfun/spar_3c157b_b10/README.md) | [J3 S](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B11 · Earth normal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3c157b&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_3c157b_b11](../../navigation/functional_block/connector/header/sparkfun/spar_3c157b_b11/README.md) | [J2 SN](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B12 · Tip output](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3c157b&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_3c157b_b12](../../navigation/functional_block/connector/header/sparkfun/spar_3c157b_b12/README.md) | [J7 T](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B13 · Tip normal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3c157b&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_3c157b_b13](../../navigation/functional_block/connector/header/sparkfun/spar_3c157b_b13/README.md) | [J4 TN](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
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
