# Hardware/SparkFun Fuse Breakout Board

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

OOMP matched **0 of 5 eligible references (0.0%)**. Those matches cover 0 distinct catalogue entries. The matcher excluded 17 other references. The PCB contains 16 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| — | 0 | — | No accepted matches | — |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| F1 | FUSEX20MM | FUSE_5MM | Component family was inferred, but package size was not. |
| F2 | 72V/0.25A | PTH | No supported OOMP component family could be inferred. |
| J1 | CONN_025MM | SCREWTERMINAL-5MM-2 | Component family was inferred, but package size was not. |
| J2 | POWER_JACKPTH_LOCK | POWER_JACK_PTH_LOCK | No supported OOMP component family could be inferred. |
| J3 | CONN_025MM | SCREWTERMINAL-5MM-2 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun-Fuse-Breakout-Board)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41e253) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_fuse_breakout_board_spark_fun_fuse_breakout_board_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [power](../../navigation/board_pattern/power/README.md) / [protection](../../navigation/board_pattern/power/protection/README.md) / [example_0001](../board_pattern_power_protection/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Fuse Breakout Board modules">](oomp_normalized/presentation/module_square.svg)

[Power](#circuit-1) | [Terminal](#circuit-2) | [Fuse](#circuit-3) | [Overcurrent](#circuit-4)

<a name="circuit-1"></a>
### Power · J2 · POWER_JACKPTH_LOCK

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Power · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41e253&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [example_0018](../functional_block_connector_power/example/example_0018/README.md) | J2 POWER_JACKPTH_LOCK (unmatched) |

<a name="circuit-2"></a>
### Terminal · 2 × CONN_025MM

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Terminal · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41e253&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0184](../functional_block_connector_terminal/example/example_0184/README.md) | J1 CONN_025MM (unmatched) |
| [B3 · Terminal · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41e253&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0185](../functional_block_connector_terminal/example/example_0185/README.md) | J3 CONN_025MM (unmatched) |

<a name="circuit-3"></a>
### Fuse · F1 · FUSEX20MM

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Fuse · F1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41e253&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [fuse](../../navigation/functional_block/protection/fuse/README.md) / [example_0017](../functional_block_protection_fuse/example/example_0017/README.md) | F1 FUSEX20MM (unmatched) |

<a name="circuit-4"></a>
### Overcurrent · F2 · 72V/0.25A

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Overcurrent · F2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41e253&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [example_0033](../functional_block_protection_overcurrent/example/example_0033/README.md) | F2 72V/0.25A (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

5 blocks · 11 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
