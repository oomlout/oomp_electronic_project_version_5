# Hardware/RS485_Breakout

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

OOMP matched **11 of 14 eligible references (78.6%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 15 other references. The PCB contains 19 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C3 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP6, JP7, JP8, JP15 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP9 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED3 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0603_220_ohm`](https://oom.lt/electronic_resistor_0603_220_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| JP2 | M03SCREW | SCREWTERMINAL-3.5MM-3 | No supported OOMP component family could be inferred. |
| JP4 | RJ45-8PTH | RJ45-8 | No supported OOMP component family could be inferred. |
| U2 | RS485SOIC | SO08 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/RS-485_Breakout)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=542366) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_rs_485_breakout_rs485_breakout_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [rs485](../../navigation/board_pattern/interface/rs485/README.md) / [sparkfun](../../navigation/board_pattern/interface/rs485/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="RS485 Breakout modules">](oomp_normalized/presentation/module_square.svg)

[Indicator](#indicator-blocks) | [Communication](#communication-blocks) | [Connector](#connector-blocks) | [Power supply](#power-supply-blocks)

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=542366&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_542366](../../navigation/functional_block/indicator/activity/sparkfun/spar_542366/README.md) | [LED3 Green](https://oom.lt/electronic_led_0603_green) · [R3 330](https://oom.lt/electronic_resistor_0603_330_ohm) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Termination](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=542366&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [rs485](../../navigation/functional_block/communication/rs485/README.md) / [termination](../../navigation/functional_block/communication/rs485/termination/README.md) / [sparkfun](../../navigation/functional_block/communication/rs485/termination/sparkfun/README.md) / [spar_542366](../../navigation/functional_block/communication/rs485/termination/sparkfun/spar_542366/README.md) | [R4 220](https://oom.lt/electronic_resistor_0603_220_ohm) (candidate) |
| [B3 · Transceiver](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=542366&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [rs485](../../navigation/functional_block/communication/rs485/README.md) / [transceiver](../../navigation/functional_block/communication/rs485/transceiver/README.md) / [sparkfun](../../navigation/functional_block/communication/rs485/transceiver/sparkfun/README.md) / [spar_542366](../../navigation/functional_block/communication/rs485/transceiver/sparkfun/spar_542366/README.md) | U2 RS485SOIC (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=542366&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_542366](../../navigation/functional_block/connector/header/sparkfun/spar_542366/README.md) | [JP3 M03PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B5 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=542366&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_542366_b5](../../navigation/functional_block/connector/header/sparkfun/spar_542366_b5/README.md) | [JP1 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B6 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=542366&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_542366_b6](../../navigation/functional_block/connector/header/sparkfun/spar_542366_b6/README.md) | [JP9 M05PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |
| [B7 · Modular](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=542366&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [modular](../../navigation/functional_block/connector/modular/README.md) / [sparkfun](../../navigation/functional_block/connector/modular/sparkfun/README.md) / [spar_542366](../../navigation/functional_block/connector/modular/sparkfun/spar_542366/README.md) | JP4 RJ45-8PTH (unmatched) |
| [B8 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=542366&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [sparkfun](../../navigation/functional_block/connector/terminal/sparkfun/README.md) / [spar_542366](../../navigation/functional_block/connector/terminal/sparkfun/spar_542366/README.md) | JP2 M03SCREW (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=542366&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_542366](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_542366/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U2 DI connects RX-I and RO connects TX-O. RTS controls both DE and /RE. R4 spans A and B.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

9 blocks · 39 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Resolve R4 termination value 220 against the 22OHM symbol.
<!-- catalogue-blocks:end -->
