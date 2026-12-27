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
