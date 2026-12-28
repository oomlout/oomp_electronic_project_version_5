# floppy IDC to SMT rev A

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

OOMP matched **6 of 10 eligible references (60.0%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 35 other references. The PCB contains 13 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_16_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3 | 3 | [`electronic_resistor_array_4_x_0603_convex_2200_ohm_8_pin`](https://oom.lt/electronic_resistor_array_4_x_0603_convex_2200_ohm_8_pin) | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | awaiting render |
| R4 | 1 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | CAP_CERAMIC0805-NOOUTLINE | 0805-NO | The component value could not be normalized into an OOMP ID. |
| C2 | CAP_CERAMIC0805-NOOUTLINE | 0805-NO | The component value could not be normalized into an OOMP ID. |
| U1 | 74LCX245 | TSSOP20 | No supported OOMP component family could be inferred. |
| U2 | 74LCX245 | TSSOP20 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit_Floppy_PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c5824e) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_floppy_pcb_floppy_idc_to_smt_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [floppy](../../navigation/board_pattern/interface/floppy/README.md) / [example_0001](../board_pattern_interface_floppy/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="floppy IDC to SMT modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0720/README.md) |

[Buffer](#circuit-1) | [Fpc](#circuit-2) | [Power header](#circuit-3) | [Power and data header](#circuit-4) | [Data only header](#circuit-5)

<a name="circuit-1"></a>
### Buffer · 2 × 74LCX245

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Buffer · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c5824e&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [buffer](../../navigation/functional_block/communication/buffer/README.md) / [74lcx245](../../navigation/functional_block/communication/buffer/74lcx245/README.md) / [example_0002](../functional_block_communication_buffer_74lcx245/example/example_0002/README.md)<br>↳ Local bypass · C2 CAP_CERAMIC0805-NOOUTLINE · 5.0V to GND | U1 74LCX245 (unmatched) · [R1 2.2K](https://oom.lt/electronic_resistor_array_4_x_0603_convex_2200_ohm_8_pin) · [R2 2.2K](https://oom.lt/electronic_resistor_array_4_x_0603_convex_2200_ohm_8_pin) · C2 CAP_CERAMIC0805-NOOUTLINE (unmatched) |
| [B2 · Buffer · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c5824e&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [buffer](../../navigation/functional_block/communication/buffer/README.md) / [74lcx245](../../navigation/functional_block/communication/buffer/74lcx245/README.md) / [example_0003](../functional_block_communication_buffer_74lcx245/example/example_0003/README.md)<br>↳ Local bypass · C1 CAP_CERAMIC0805-NOOUTLINE · VDDIO to GND | U2 74LCX245 (unmatched) · [R3 2.2K](https://oom.lt/electronic_resistor_array_4_x_0603_convex_2200_ohm_8_pin) · [R4 2.2K](https://oom.lt/electronic_resistor_0603_2200_ohm) · C1 CAP_CERAMIC0805-NOOUTLINE (unmatched) |

<a name="circuit-2"></a>
### Fpc · FDD2 · FLOPPY_FPC

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Fpc · FDD2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c5824e&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [fpc](../../navigation/functional_block/connector/fpc/README.md) / [example_0019](../functional_block_connector_fpc/example/example_0019/README.md) | FDD2 FLOPPY_FPC (unmatched) |

<a name="circuit-3"></a>
### Power header · JP2 · 4 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Power header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c5824e&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1026](../functional_block_connector_header/example/example_1026/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP2 Power](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-4"></a>
### Power and data header · JP3 · 16 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Power and data header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c5824e&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1027](../functional_block_connector_header/example/example_1027/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP3 breadboard](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) |

<a name="circuit-5"></a>
### Data only header · FDD1 · 2 × 17 · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Data only header · FDD1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c5824e&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [floppy](../../navigation/functional_block/connector/header/floppy/README.md) / [example_0002](../functional_block_connector_header_floppy/example/example_0002/README.md)<br>FDD1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/data/header/2_54_mm/dual_row/README.md) | FDD1 FLOPPY_IDC_SHROUDED (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U1 marked 74LCX245 takes 5.0V at VCC. Verify compatibility. U2 takes VDDIO. FDD1 SELECT0 maps to FDD2 SELECT.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

6 blocks · 148 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B4) | Floppy supply | Pin 4 supplies 5V. Pin 3 returns GND and pins 1 and 2 have no assigned net. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B5) | Floppy host | Controls feed U1. INDEX, RDDATA, WRPROT, TRACK0 and READY return via U2. Pin 2 is VDDIO. |
| [FDD1](oomp_normalized/presentation/functional_blocks.html#B6) | Floppy IDC | Disk signals share FDD2. U1 sends controls and U2 returns status and read data. |
<!-- catalogue-blocks:end -->
