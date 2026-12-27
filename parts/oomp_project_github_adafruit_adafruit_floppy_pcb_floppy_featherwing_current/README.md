# floppy featherwing rev A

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

OOMP matched **3 of 5 eligible references (60.0%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 7 other references. The PCB contains 6 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_16_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0805_2200_ohm`](https://oom.lt/electronic_resistor_0805_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| MS1 | FEATHERWING | FEATHERWING | No supported OOMP component family could be inferred. |
| X1 | 3.5mm | TERMBLOCK_1X2-3.5MM | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit_Floppy_PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6e57e9) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_floppy_pcb_floppy_featherwing_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [passive_adapter](../../navigation/board_pattern/passive_adapter/README.md) / [floppy](../../navigation/board_pattern/passive_adapter/floppy/README.md) / [adafruit](../../navigation/board_pattern/passive_adapter/floppy/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="floppy featherwing modules">](oomp_normalized/presentation/module_square.svg)

[Configuration](#configuration-blocks) | [Connector](#connector-blocks)

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Pullup](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6e57e9&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pullup](../../navigation/functional_block/configuration/pullup/README.md) / [adafruit](../../navigation/functional_block/configuration/pullup/adafruit/README.md) / [adaf_6e57e9](../../navigation/functional_block/configuration/pullup/adafruit/adaf_6e57e9/README.md) | [R1 2.2K](https://oom.lt/electronic_resistor_0805_2200_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Disk signals](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6e57e9&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_6e57e9](../../navigation/functional_block/connector/header/adafruit/adaf_6e57e9/README.md) | [JP1 HEADER-1X12](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |
| [B3 · Disk controls](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6e57e9&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_6e57e9_b3](../../navigation/functional_block/connector/header/adafruit/adaf_6e57e9_b3/README.md) | [JP3 HEADER-1X16ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) |
| [B4 · Feather](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6e57e9&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [feather](../../navigation/functional_block/connector/header/feather/README.md) / [adafruit](../../navigation/functional_block/connector/header/feather/adafruit/README.md) / [adaf_6e57e9](../../navigation/functional_block/connector/header/feather/adafruit/adaf_6e57e9/README.md) | MS1 FEATHERWING (unmatched) |
| [B5 · Floppy](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6e57e9&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [floppy](../../navigation/functional_block/connector/header/floppy/README.md) / [adafruit](../../navigation/functional_block/connector/header/floppy/adafruit/README.md) / [adaf_6e57e9](../../navigation/functional_block/connector/header/floppy/adafruit/adaf_6e57e9/README.md) | FDD1 FLOPPY_IDC_SHROUDED (unmatched) |
| [B6 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6e57e9&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [adafruit](../../navigation/functional_block/connector/terminal/adafruit/README.md) / [adaf_6e57e9](../../navigation/functional_block/connector/terminal/adafruit/adaf_6e57e9/README.md) | X1 3.5mm (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

READY becomes CHANGE and MOTOR_ON becomes ENABLE. R1 biases READDATA to 3.3V. X1 exposes USB and GND.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

6 blocks · 94 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B2) | Disk signals | CHANGE, SIDE, READDATA, PROT, TRACK0, WRITEGATE and WRITEDATA share FDD1. I²C passes through. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B3) | Disk controls | A0 to A5 carry DENSITY, INDEX, SELECT, ENABLE, DIRECTION and STEP. SPI and UART pass through. |
| [MS1](oomp_normalized/presentation/functional_blocks.html#B4) | Feather host | Host GPIO and analog rows carry floppy signals. SPI, I²C and serial contacts pass to JP1 and JP3. |
| [FDD1](oomp_normalized/presentation/functional_blocks.html#B5) | Disk IDC | Read, write and control run directly to MS1. READY uses CHANGE. R1 biases READDATA. |
<!-- catalogue-blocks:end -->
