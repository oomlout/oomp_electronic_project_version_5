# Hardware/Teensy_Ethernet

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

OOMP matched **11 of 14 eligible references (78.6%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 25 other references. The PCB contains 36 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_1206_1_nano_farad`](https://oom.lt/electronic_capacitor_1206_1_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C4 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R6, R7, R8 | 4 | [`electronic_resistor_0603_75_ohm`](https://oom.lt/electronic_resistor_0603_75_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| ST1, ST2, ST3, ST4 | 4 | [`mechanical_mounting_hole_3_1_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_1_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | Conn_02x03_2.0mm_SMD | SparkFun-Connector:2x03_2.0mm_Male_Pins_Vertical_SMD_Pegs | Component family was inferred, but package size was not. |
| J2 | RC01812 | SparkFun-Connector:RJ45_Recessed_SMD | No supported OOMP component family could be inferred. |
| U1 | B10601S | SparkFun-Semiconductor-Nonstandard:B10601S | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun_Teensy_Ethernet_Adapter)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=faafa7) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_teensy_ethernet_adapter_teensy_ethernet_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [host_adapter](../../navigation/board_pattern/host_adapter/README.md) / [ethernet](../../navigation/board_pattern/host_adapter/ethernet/README.md) / [example_0001](../board_pattern_host_adapter_ethernet/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="SparkFun Ethernet Adapter for Teensy modules">](oomp_normalized/presentation/module_square.svg)

[Ethernet](#circuit-1) | [Ethernet](#circuit-2) | [Ethernet](#circuit-3) | [Data only header](#circuit-4)

<a name="circuit-1"></a>
### Ethernet · U1 · B10601S

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Ethernet · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=faafa7&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [ethernet](../../navigation/functional_block/communication/ethernet/README.md) / [magnetics](../../navigation/functional_block/communication/ethernet/magnetics/README.md) / [example_0001](../functional_block_communication_ethernet_magnetics/example/example_0001/README.md) | U1 B10601S (unmatched) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-2"></a>
### Ethernet · R5 · 75

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Ethernet · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=faafa7&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [ethernet](../../navigation/functional_block/communication/ethernet/README.md) / [termination](../../navigation/functional_block/communication/ethernet/termination/README.md) / [example_0001](../functional_block_communication_ethernet_termination/example/example_0001/README.md) | [R5 75](https://oom.lt/electronic_resistor_0603_75_ohm) · [R6 75](https://oom.lt/electronic_resistor_0603_75_ohm) · [R7 75](https://oom.lt/electronic_resistor_0603_75_ohm) · [R8 75](https://oom.lt/electronic_resistor_0603_75_ohm) · [C1 1nF](https://oom.lt/electronic_capacitor_1206_1_nano_farad) |

<a name="circuit-3"></a>
### Ethernet · J2 · RC01812

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Ethernet · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=faafa7&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [ethernet](../../navigation/functional_block/connector/ethernet/README.md) / [example_0007](../functional_block_connector_ethernet/example/example_0007/README.md) | J2 RC01812 (unmatched) |

<a name="circuit-4"></a>
### Data only header · J1 · 2 × 3 · 2 mm

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Data only header · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=faafa7&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_3020](../functional_block_connector_header/example/example_3020/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_mm](../../navigation/functional_block/connector/data/header/2_mm/README.md) / [dual_row](../../navigation/functional_block/connector/data/header/2_mm/dual_row/README.md) | J1 Conn_02x03_2.0mm_SMD (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J1 carries TD and RD pairs, LED and return. U1 separates those pairs from J2 TX and RX. R5 to R8 share the C1 return.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

4 blocks · 45 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B4) | Ethernet pairs and LED | Access the RD and TD differential pairs, LED signal and ground on the Ethernet adapter. |
<!-- catalogue-blocks:end -->
