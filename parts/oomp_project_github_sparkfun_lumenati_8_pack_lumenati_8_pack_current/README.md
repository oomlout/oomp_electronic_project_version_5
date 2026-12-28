# Hardware/Lumenati_8-pack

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

OOMP matched **0 of 18 eligible references (0.0%)**. Those matches cover 0 distinct catalogue entries. The matcher excluded 13 other references. The PCB contains 38 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| — | 0 | — | No accepted matches | — |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | C | Pete:0603_revised | The component value could not be normalized into an OOMP ID. |
| C2 | C | Pete:0603_revised | The component value could not be normalized into an OOMP ID. |
| C3 | C | Pete:0603_revised | The component value could not be normalized into an OOMP ID. |
| C4 | C | Pete:0603_revised | The component value could not be normalized into an OOMP ID. |
| C5 | C | Pete:0603_revised | The component value could not be normalized into an OOMP ID. |
| C6 | C | Pete:0603_revised | The component value could not be normalized into an OOMP ID. |
| C7 | C | Pete:0603_revised | The component value could not be normalized into an OOMP ID. |
| C8 | C | Pete:0603_revised | The component value could not be normalized into an OOMP ID. |
| REF** | line | Pete:line | No supported OOMP component family could be inferred. |
| Ref** | Val** | Pete:STAND-OFF_115 | Component family was inferred, but package size was not. |
| U1 | APA102 | Pete:APA102_3 | No supported OOMP component family could be inferred. |
| U2 | APA102 | Pete:APA102_3 | No supported OOMP component family could be inferred. |
| U3 | APA102 | Pete:APA102_3 | No supported OOMP component family could be inferred. |
| U4 | APA102 | Pete:APA102_3 | No supported OOMP component family could be inferred. |
| U5 | APA102 | Pete:APA102_3 | No supported OOMP component family could be inferred. |
| U6 | APA102 | Pete:APA102_3 | No supported OOMP component family could be inferred. |
| U7 | APA102 | Pete:APA102_3 | No supported OOMP component family could be inferred. |
| U8 | APA102 | Pete:APA102_3 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Lumenati_8-pack)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d3a76) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_lumenati_8_pack_lumenati_8_pack_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [lighting](../../navigation/board_pattern/lighting/README.md) / [addressable_led](../../navigation/board_pattern/lighting/addressable_led/README.md) / [example_0005](../board_pattern_lighting_addressable_led/example/example_0005/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Lumenati 8 pack modules">](oomp_normalized/presentation/module_square.svg)

[Addressable LED](#circuit-1) | [Contact](#circuit-2)

<a name="circuit-1"></a>
### Addressable LED · 8 × APA102

The LED receives colour and brightness data through its control input.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Addressable LED · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d3a76&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [example_0111](../functional_block_indicator_addressable_led/example/example_0111/README.md) | U1 APA102 (unmatched) · C1 C (unmatched) |
| [B2 · Addressable LED · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d3a76&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [example_0112](../functional_block_indicator_addressable_led/example/example_0112/README.md) | U2 APA102 (unmatched) · C2 C (unmatched) |
| [B3 · Addressable LED · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d3a76&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [example_0113](../functional_block_indicator_addressable_led/example/example_0113/README.md) | U3 APA102 (unmatched) · C3 C (unmatched) |
| [B4 · Addressable LED · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d3a76&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [example_0114](../functional_block_indicator_addressable_led/example/example_0114/README.md) | U4 APA102 (unmatched) · C4 C (unmatched) |
| [B5 · Addressable LED · U5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d3a76&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [example_0115](../functional_block_indicator_addressable_led/example/example_0115/README.md) | U5 APA102 (unmatched) · C5 C (unmatched) |
| [B6 · Addressable LED · U6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d3a76&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [example_0116](../functional_block_indicator_addressable_led/example/example_0116/README.md) | U6 APA102 (unmatched) · C6 C (unmatched) |
| [B7 · Addressable LED · U7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d3a76&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [example_0117](../functional_block_indicator_addressable_led/example/example_0117/README.md) | U7 APA102 (unmatched) · C7 C (unmatched) |
| [B8 · Addressable LED · U8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d3a76&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [example_0118](../functional_block_indicator_addressable_led/example/example_0118/README.md) | U8 APA102 (unmatched) · C8 C (unmatched) |

<a name="circuit-2"></a>
### Contact · 2 × 5V · 2 × GND + 4 more

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Contact · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d3a76&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0261](../functional_block_connector_contact/example/example_0261/README.md) | J3 5V (unmatched) |
| [B10 · Contact · J7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d3a76&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0261](../functional_block_connector_contact/example/example_0261/README.md) | J7 5V (unmatched) |
| [B11 · Contact · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d3a76&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0256](../functional_block_connector_contact/example/example_0256/README.md) | J1 CI (unmatched) |
| [B12 · Contact · J5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d3a76&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0257](../functional_block_connector_contact/example/example_0257/README.md) | J5 CO (unmatched) |
| [B13 · Contact · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d3a76&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0258](../functional_block_connector_contact/example/example_0258/README.md) | J2 DI (unmatched) |
| [B14 · Contact · J6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d3a76&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0259](../functional_block_connector_contact/example/example_0259/README.md) | J6 DO (unmatched) |
| [B15 · Contact · J4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d3a76&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0260](../functional_block_connector_contact/example/example_0260/README.md) | J4 GND (unmatched) |
| [B16 · Contact · J8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d3a76&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0260](../functional_block_connector_contact/example/example_0260/README.md) | J8 GND (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J1/J2 feed U1 clock/data. U8 drives J5/J6. M01PTH uses rear SMD lands. The sheet says 0.1uF, the PCB says C.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

16 blocks · 72 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
