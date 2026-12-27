# Hardware/Connector/SparkFun RTK Facet - External Connector

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_rtk_facet_connector_spark_fun_rtk_facet_external_connector_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

[![Studio render of the populated PCB](oomp_normalized/presentation/previews/pcb_studio.webp)](oomp_normalized/presentation/images/pcb_studio.png)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## OOMP component placement

[![OOMP component placement](oomp_normalized/presentation/previews/board.webp)](oomp_normalized/presentation/data/generated_data/src/board.png)

## Other board views

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **4 of 13 eligible references (30.8%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 48 other references. The PCB contains 42 footprints. The last render placed 4 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| J11, J12 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R16, R17 | 2 | [`electronic_resistor_0603_5100_ohm`](https://oom.lt/electronic_resistor_0603_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D6 | PRTR5V0U2F | SOT886 | Component family was inferred, but package size was not. |
| F1 | 6V 0.5A | 0805 | No supported OOMP component family could be inferred. |
| F3 | 6V/2A | 1210 | No supported OOMP component family could be inferred. |
| J1 | FPC_12_0.5MM_BACKFLIP | FPC_12_DOUBLESIDED_BACKFLIP | No supported OOMP component family could be inferred. |
| J2 | CONN_04JST-SMD-LOCKING | JST-4-SMD-1.25MM-LOCKING | Component family was inferred, but package size was not. |
| J4 | Qwiic | JST04_1MM_RA | JST SH match requires a compatible mating direction, signal pads and mounting tabs. |
| J5 | u-blox USB | USB-C-16P-2LAYER-PADS | Component family was inferred, but package size was not. |
| J6 | FPC_12_0.5MM_BACKFLIP | FPC_12_DOUBLESIDED_BACKFLIP | No supported OOMP component family could be inferred. |
| J9 | CONN_04JST-SMD-LOCKING | JST-4-SMD-1.25MM-LOCKING | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun_RTK_Facet)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8bb00f) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_rtk_facet_connector_spark_fun_rtk_facet_external_connector_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [rtk_adapter](../../navigation/board_pattern/interface/rtk_adapter/README.md) / [sparkfun](../../navigation/board_pattern/interface/rtk_adapter/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Spark Fun RTK Facet External Connector modules">](oomp_normalized/presentation/module_square.svg)

[Connector](#connector-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Protection](#protection-blocks)

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · I2C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8bb00f&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [sparkfun](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/README.md) / [spar_8bb00f](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/spar_8bb00f/README.md) | J4 Qwiic Right Angle (unmatched) |
| [B5 · Flex](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8bb00f&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [flex](../../navigation/functional_block/connector/flex/README.md) / [sparkfun](../../navigation/functional_block/connector/flex/sparkfun/README.md) / [spar_8bb00f](../../navigation/functional_block/connector/flex/sparkfun/spar_8bb00f/README.md) | J1 FPC_12_0.5MM_BACKFLIP (unmatched) |
| [B6 · Flex](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8bb00f&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [flex](../../navigation/functional_block/connector/flex/README.md) / [sparkfun](../../navigation/functional_block/connector/flex/sparkfun/README.md) / [spar_8bb00f_b6](../../navigation/functional_block/connector/flex/sparkfun/spar_8bb00f_b6/README.md) | J6 FPC_12_0.5MM_BACKFLIP (unmatched) |
| [B7 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8bb00f&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_8bb00f](../../navigation/functional_block/connector/header/sparkfun/spar_8bb00f/README.md) | [J11 CONN_041X04_NO_SILK_NO_POP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B8 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8bb00f&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_8bb00f_b8](../../navigation/functional_block/connector/header/sparkfun/spar_8bb00f_b8/README.md) | [J12 CONN_041X04_NO_SILK_NO_POP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B9 · Uart](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8bb00f&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [sparkfun](../../navigation/functional_block/connector/uart/sparkfun/README.md) / [spar_8bb00f](../../navigation/functional_block/connector/uart/sparkfun/spar_8bb00f/README.md) | J2 CONN_04JST-SMD-LOCKING (unmatched) |
| [B10 · Uart](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8bb00f&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [sparkfun](../../navigation/functional_block/connector/uart/sparkfun/README.md) / [spar_8bb00f_b10](../../navigation/functional_block/connector/uart/sparkfun/spar_8bb00f_b10/README.md) | J9 CONN_04JST-SMD-LOCKING (unmatched) |
| [B11 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8bb00f&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [sparkfun](../../navigation/functional_block/connector/usb/sparkfun/README.md) / [spar_8bb00f](../../navigation/functional_block/connector/usb/sparkfun/spar_8bb00f/README.md) | [J5 u-blox USB](https://oom.lt/electronic_connector_usb_c_surface_mount_16_pin) (candidate) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8bb00f&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_8bb00f](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_8bb00f/README.md) | [R16 5.1k](https://oom.lt/electronic_resistor_0603_5100_ohm) |
| [B3 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8bb00f&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_8bb00f_b3](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_8bb00f_b3/README.md) | [R17 5.1k](https://oom.lt/electronic_resistor_0603_5100_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8bb00f&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_8bb00f](../../navigation/functional_block/configuration/strap/sparkfun/spar_8bb00f/README.md) | MEAS0 JUMPER-COMBO_2_NC_TRACE (unmatched) |

### Protection blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Overcurrent](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8bb00f&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [sparkfun](../../navigation/functional_block/protection/overcurrent/sparkfun/README.md) / [spar_8bb00f](../../navigation/functional_block/protection/overcurrent/sparkfun/spar_8bb00f/README.md) | F1 6V 0.5A (unmatched) |
| [B13 · Overcurrent](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8bb00f&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [sparkfun](../../navigation/functional_block/protection/overcurrent/sparkfun/README.md) / [spar_8bb00f_b13](../../navigation/functional_block/protection/overcurrent/sparkfun/spar_8bb00f_b13/README.md) | F3 6V/2A (unmatched) |
| [B14 · Transient suppression](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8bb00f&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [transient_suppression](../../navigation/functional_block/protection/transient_suppression/README.md) / [sparkfun](../../navigation/functional_block/protection/transient_suppression/sparkfun/README.md) / [spar_8bb00f](../../navigation/functional_block/protection/transient_suppression/sparkfun/spar_8bb00f/README.md) | D6 PRTR5V0U2F (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J2 and J12 carry external serial. J9 and J11 carry ZED serial with battery feed via F1. USB reaches J6 via D6.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

14 blocks · 76 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
