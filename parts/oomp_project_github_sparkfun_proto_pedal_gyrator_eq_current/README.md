# projects/gyrator-eq/EagleFiles/gyrator-eq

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

OOMP matched **2 of 28 eligible references (7.1%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 9 other references. The PCB contains 29 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| J1, J2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 10uf | CPOL-RADIAL-10UF-25V | Component family was inferred, but package size was not. |
| C2 | 0.1uf | CAP-PTH-SMALL-KIT | Component family was inferred, but package size was not. |
| C3 | 10uf | CPOL-RADIAL-10UF-25V | Component family was inferred, but package size was not. |
| C4 | 0.01uf | CAP-PTH-SMALL | Component family was inferred, but package size was not. |
| C5 | 0.1uf | CAP-PTH-SMALL | Component family was inferred, but package size was not. |
| C6 | 0.1uf | CAP-PTH-SMALL | Component family was inferred, but package size was not. |
| C7 | 1uf | CPOL-RADIAL-10UF-25V | Component family was inferred, but package size was not. |
| C8 | 1uf | CPOL-RADIAL-10UF-25V | Component family was inferred, but package size was not. |
| C9 | 1uf | CPOL-RADIAL-10UF-25V | Component family was inferred, but package size was not. |
| C10 | 100pf | CAP-PTH-SMALL | Component family was inferred, but package size was not. |
| IC1 | LM358 | DIP08 | No supported OOMP component family could be inferred. |
| IC2 | LM358 | DIP08 | No supported OOMP component family could be inferred. |
| Q1 | 5LN01SP | TO-92-AMMO | Component family was inferred, but package size was not. |
| R1 | 10k | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R2 | 10k | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R3 | 10k | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R4 | 100K | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R5 | 100K | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R6 | 47 | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R7 | 2.2k | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R8 | 2.2k | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R9 | 2.2k | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R10 | 2.2k | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R11 | 1M | AXIAL-0.3 | Component family was inferred, but package size was not. |
| RV1 | 10k | POT_ALPHA_RV16AF-20 | PCB pad count or mounting type conflicts with the inferred part. |
| RV2 | 10k | POT_ALPHA_RV16AF-20 | PCB pad count or mounting type conflicts with the inferred part. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Proto_Pedal)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ff3de6) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_proto_pedal_gyrator_eq_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [audio](../../navigation/board_pattern/audio/README.md) / [equalizer](../../navigation/board_pattern/audio/equalizer/README.md) / [example_0001](../board_pattern_audio_equalizer/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="gyrator eq modules">](oomp_normalized/presentation/module_square.svg)

[Input](#circuit-1) | [Amplifier](#circuit-2) | [Filter](#circuit-3) | [Audio input header](#circuit-4)

<a name="circuit-1"></a>
### Input · Q1 · 5LN01SP

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Input · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ff3de6&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [input](../../navigation/functional_block/audio/input/README.md) / [example_0012](../functional_block_audio_input/example/example_0012/README.md) | Q1 5LN01SP (unmatched) · C2 0.1uf (unmatched) · R11 1M (unmatched) · R3 10k (unmatched) · C1 10uf (unmatched) |

<a name="circuit-2"></a>
### Amplifier · IC1 · LM358

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Amplifier · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ff3de6&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [amplifier](../../navigation/functional_block/audio/amplifier/README.md) / [example_0055](../functional_block_audio_amplifier/example/example_0055/README.md) | IC1 LM358 (unmatched) · R1 10k (unmatched) · R2 10k (unmatched) · R4 100K (unmatched) · R5 100K (unmatched) · R6 47 (unmatched) · C10 100pf (unmatched) · C3 10uf (unmatched) |

<a name="circuit-3"></a>
### Filter · IC2 · LM358

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Filter · IC2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ff3de6&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [filter](../../navigation/functional_block/audio/filter/README.md) / [example_0012](../functional_block_audio_filter/example/example_0012/README.md) | IC2 LM358 (unmatched) · RV1 10k (unmatched) · C4 0.01uf (unmatched) · R7 2.2k (unmatched) · R8 2.2k (unmatched) · C5 0.1uf (unmatched) · C6 0.1uf (unmatched) · RV2 10k (unmatched) · C8 1uf (unmatched) · C7 1uf (unmatched) · R9 2.2k (unmatched) · R10 2.2k (unmatched) · C9 1uf (unmatched) |

<a name="circuit-4"></a>
### Audio input header · 2 × 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Audio input header · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ff3de6&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_3040](../functional_block_connector_header/example/example_3040/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) | [J1 input](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B5 · Audio output header · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ff3de6&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_3041](../functional_block_connector_header/example/example_3041/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) | [J2 output](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

IC1 section B buffers R4/R5 as VREF. RV1 and RV2 span the two IC1A inputs. IC2 sections feed the respective RC branches.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

5 blocks · 69 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B4) | Audio input | J1 couples through C2 to Q1 gate. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B5) | Audio output | C3 couples the output after R6 to J2. |
<!-- catalogue-blocks:end -->
