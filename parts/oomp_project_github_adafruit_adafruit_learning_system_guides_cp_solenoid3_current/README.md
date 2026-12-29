# BLE_Client_Server/Eagle/CP_Solenoid3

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

OOMP matched **0 of 8 eligible references (0.0%)**. Those matches cover 0 distinct catalogue entries. The matcher excluded 1 other references. The PCB contains 8 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| — | 0 | — | No accepted matches | — |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 82nF | C025-025X050 | Component family was inferred, but package size was not. |
| D1 | 1N4004 | DO41-10 | Component family was inferred, but package size was not. |
| LED0 | B2B-PH-K-S | B2B-PH-K-S | Component family was inferred, but package size was not. |
| MS1 | FEATHERWING_NODIM | FEATHERWING_DIM | No supported OOMP component family could be inferred. |
| Q2 | IRLB8721 | TO220 | Component family was inferred, but package size was not. |
| R1 | 10K | 0207_10 | Component family was inferred, but package size was not. |
| R2 | 15M | 0414_15 | Component family was inferred, but package size was not. |
| SOLENOID0 | B2B-PH-K-S | B2B-PH-K-S | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit_Learning_System_Guides)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8697da) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_learning_system_guides_cp_solenoid3_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [drive](../../navigation/board_pattern/drive/README.md) / [solenoid](../../navigation/board_pattern/drive/solenoid/README.md) / [example_0001](../board_pattern_drive_solenoid/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="CP Solenoid3 modules">](oomp_normalized/presentation/module_square.svg)

[Capacitor](#circuit-1) | [Diode](#circuit-2) | [Rail bias](#circuit-3) | [Transistor](#circuit-4) | [Contact](#circuit-5) | [Feather](#circuit-6)

<a name="circuit-1"></a>
### Capacitor · C1 · 82nF

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Capacitor · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8697da&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0287](../functional_block_analog_capacitor/example/example_0287/README.md) | C1 82nF (unmatched) |

<a name="circuit-2"></a>
### Diode · D1 · 1N4004

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Diode · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8697da&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0159](../functional_block_analog_diode/example/example_0159/README.md) | D1 1N4004 (unmatched) |

<a name="circuit-3"></a>
### Rail bias · 10K · 15M

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Rail bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8697da&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0378](../functional_block_analog_rail_bias/example/example_0378/README.md) | R1 10K (unmatched) |
| [B4 · Rail bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8697da&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0379](../functional_block_analog_rail_bias/example/example_0379/README.md) | R2 15M (unmatched) |

<a name="circuit-4"></a>
### Transistor · Q2 · IRLB8721

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Transistor · Q2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8697da&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [example_0043](../functional_block_analog_transistor/example/example_0043/README.md) | Q2 IRLB8721 (unmatched) |

<a name="circuit-5"></a>
### Contact · 2 × B2B-PH-K-S

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Contact · LED0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8697da&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0050](../functional_block_connector_contact/example/example_0050/README.md) | LED0 B2B-PH-K-S (unmatched) |
| [B7 · Contact · SOLENOID0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8697da&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0051](../functional_block_connector_contact/example/example_0051/README.md) | SOLENOID0 B2B-PH-K-S (unmatched) |

<a name="circuit-6"></a>
### Feather · MS1 · FEATHERWING_NODIM

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Feather · MS1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8697da&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [feather](../../navigation/functional_block/connector/feather/README.md) / [example_0015](../functional_block_connector_feather/example/example_0015/README.md) | MS1 FEATHERWING_NODIM (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

8 blocks · 43 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.
<!-- catalogue-blocks:end -->
