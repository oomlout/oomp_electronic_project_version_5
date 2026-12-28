# Adafruit FPC Breakout - Pi 5 DSI - RP2350 HSTX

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

OOMP matched **3 of 4 eligible references (75.0%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 26 other references. The PCB contains 29 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_17_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_17_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$2, U$3 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CN1 | 22p BOTTOM 0.5mm FPC | FPC_22PIN | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-FPC-Breakout-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d66e53) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_fpc_breakout_pcb_adafruit_fpc_breakout_pi_5_dsi_rp2350_hstx_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [passive_adapter](../../navigation/board_pattern/passive_adapter/README.md) / [flex](../../navigation/board_pattern/passive_adapter/flex/README.md) / [example_0001](../board_pattern_passive_adapter_flex/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit FPC Breakout Pi 5 DSI RP2350 HSTX modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0852/README.md) |

[Flex](#circuit-1) | [I²C header](#circuit-2)

<a name="circuit-1"></a>
### Flex · CN1 · 22p BOTTOM 0.5mm FPC

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Flex · CN1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d66e53&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [flex](../../navigation/functional_block/connector/flex/README.md) / [example_0010](../functional_block_connector_flex/example/example_0010/README.md) | CN1 22p BOTTOM 0.5mm FPC (unmatched) |

<a name="circuit-2"></a>
### I²C header · JP1 · 17 pads · 2.54 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · I²C header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d66e53&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1089](../functional_block_connector_header/example/example_1089/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [JP1 HEADER-1X17](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_17_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1 carries all four differential pairs plus CK, camera bus, two control lines and CAM_3V3 from CN1. Seven ground contacts converge on two header returns.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

2 blocks · 39 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B2) | I²C access | Connect a controller to the clock and data pair · Exposes CAM_3V3, CAM_IO0, CAM_IO1, CAM_SCL, CAM_SDA, CK+, CK- and more · connects to CN1 22p BOTTOM 0.5mm FPC |
<!-- catalogue-blocks:end -->
