# Adafruit RS232 Pal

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

OOMP matched **9 of 10 eligible references (90.0%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 31 other references. The PCB contains 33 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C18 | 4 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C17 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$2, U$3 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC2 | MAX3232 TSSOP | TSSOP16 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-RS232-Pal-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=51200b) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_rs232_pal_pcb_adafruit_rs232_pal_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [rs232](../../navigation/board_pattern/interface/rs232/README.md) / [adafruit](../../navigation/board_pattern/interface/rs232/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit RS232 Pal modules">](oomp_normalized/presentation/module_square.svg)

[Communication](#communication-blocks) | [Connector](#connector-blocks) | [Power supply](#power-supply-blocks)

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · RS232 transceiver](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=51200b&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [rs232](../../navigation/functional_block/communication/rs232/README.md) / [transceiver](../../navigation/functional_block/communication/rs232/transceiver/README.md) / [adafruit](../../navigation/functional_block/communication/rs232/transceiver/adafruit/README.md) / [adaf_51200b](../../navigation/functional_block/communication/rs232/transceiver/adafruit/adaf_51200b/README.md) | IC2 MAX3232 TSSOP (unmatched) · [C18 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C1 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C2 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C3 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=51200b&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_51200b](../../navigation/functional_block/connector/header/adafruit/adaf_51200b/README.md) | [JP1 HEADER-1X670MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B3 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=51200b&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_51200b_b3](../../navigation/functional_block/connector/header/adafruit/adaf_51200b_b3/README.md) | [JP2 HEADER-1X670MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=51200b&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_bcd36b_b7](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_bcd36b_b7/README.md) | [C17 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1 carries T inputs and R outputs. JP2 carries T outputs, R inputs and both pump rails. C18 and C1 are flying capacitors.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

4 blocks · 38 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
