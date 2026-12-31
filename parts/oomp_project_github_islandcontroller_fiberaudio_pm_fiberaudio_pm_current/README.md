# fiberaudio-pm

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_islandcontroller_fiberaudio_pm_fiberaudio_pm_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_islandcontroller_fiberaudio_pm_fiberaudio_pm_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **4 of 7 eligible references (57.1%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 8 other references. The PCB contains 8 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C21, C31 | 2 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C32 | 1 | [`electronic_capacitor_0805_33_pico_farad`](https://oom.lt/electronic_capacitor_0805_33_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J2 | PLT237/T10WH | custom:Connector_T10 | No supported OOMP component family could be inferred. |
| J3 | PLR237/T10BK | custom:Connector_T10 | No supported OOMP component family could be inferred. |
| L31 | 47u | Inductor_SMD:L_0805_2012Metric | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/islandcontroller/fiberaudio-pm)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a14664) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_islandcontroller_fiberaudio_pm_fiberaudio_pm_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [audio](../../navigation/board_pattern/audio/README.md) / [example_0057](../board_pattern_audio/example/example_0057/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="fiberaudio-pm modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [UART](../interface_digital_uart/example/example_0538/README.md) |

[Six-pin interface](#circuit-1) | [PLT237 optical transmitter](#circuit-2) | [PLR237 optical receiver](#circuit-3)

<a name="circuit-1"></a>
### Six-pin interface · J1 · 6 pads · 2.54 mm

A header exposes board signals on a row or grid of contacts.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Six-pin interface · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a14664&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [power_data](../../navigation/functional_block/connector/header/power_data/README.md) / [example_0011](../functional_block_connector_header_power_data/example/example_0011/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [J1 Conn_01x06](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-2"></a>
### PLT237 optical transmitter · J2 · PLT237/T10WH

| Circuit and taxonomy | Components |
|---|---|
| [B2 · PLT237 optical transmitter · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a14664&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [optical](../../navigation/functional_block/communication/optical/README.md) / [transmitter](../../navigation/functional_block/communication/optical/transmitter/README.md) / [example_0001](../functional_block_communication_optical_transmitter/example/example_0001/README.md) | J2 PLT237/T10WH (unmatched) · [C21 100n](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |

<a name="circuit-3"></a>
### PLR237 optical receiver · J3 · PLR237/T10BK

| Circuit and taxonomy | Components |
|---|---|
| [B3 · PLR237 optical receiver · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a14664&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [optical](../../navigation/functional_block/communication/optical/README.md) / [receiver](../../navigation/functional_block/communication/optical/receiver/README.md) / [example_0001](../functional_block_communication_optical_receiver/example/example_0001/README.md) | J3 PLR237/T10BK (unmatched) · L31 47u (unmatched) · [C31 100n](https://oom.lt/electronic_capacitor_0805_100_nano_farad) · [C32 33p](https://oom.lt/electronic_capacitor_0805_33_pico_farad) |

### Circuit diagrams

[Six-pin interface](oomp_normalized/presentation/modules/B1.svg) · [PLT237 optical transmitter](oomp_normalized/presentation/modules/B2.svg) · [PLR237 optical receiver](oomp_normalized/presentation/modules/B3.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

[UART](oomp_normalized/presentation/classifications/interface_digital_uart.svg)

[Source at 7be519af1b](https://github.com/islandcontroller/fiberaudio-pm/tree/7be519af1b6305db7ed45f4ee86b7e9a9f13ae82) · [Source manifest](../../config/part_details/oomp_project_github_islandcontroller_fiberaudio_pm_fiberaudio_pm_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 4 placements, 0 missing models and 0 placements to review. 3 footprints remain unmatched.

Original design from [islandcontroller/fiberaudio-pm](https://github.com/islandcontroller/fiberaudio-pm). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE](../../config/part_details/oomp_project_github_islandcontroller_fiberaudio_pm_fiberaudio_pm_current/original/upstream/1-LICENSE) · [2-README.md](../../config/part_details/oomp_project_github_islandcontroller_fiberaudio_pm_fiberaudio_pm_current/original/upstream/2-README.md)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

An optical audio interface pairs separate transmit and receive modules with a six-position header.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

3 blocks · 24 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

J3 pin 1 is labelled VCC in the PCB pad data despite its generated net name referring to ground. Confirm against the schematic. Pins 1 and 4 of J1 are unused.
<!-- catalogue-blocks:end -->
