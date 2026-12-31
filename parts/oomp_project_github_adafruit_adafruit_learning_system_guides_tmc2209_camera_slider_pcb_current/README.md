# TMC2209_Camera_Slider/PCB_Files/TMC2209_Camera_Slider_PCB_revB

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_learning_system_guides_tmc2209_camera_slider_pcb_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_learning_system_guides_tmc2209_camera_slider_pcb_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| KiCad populated view | Isometric view |
| :---: | :---: |
| [![KiCad populated view](oomp_normalized/presentation/previews/pcb_3d_populated.webp)](oomp_normalized/presentation/images/pcb_3d_populated.png) | [![Isometric view](oomp_normalized/presentation/previews/pcb_isometric.webp)](oomp_normalized/presentation/images/pcb_isometric.png) |

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **12 of 18 eligible references (66.7%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 121 other references. The PCB contains 114 footprints. The last render placed 6 component models. Check model coverage for X2, R1, J1, X1, R2, DCJACK0, J2. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| E$1, E$2, E$3, E$5 | 4 | [`mechanical_mounting_hole_3_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_3_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| J1, J2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| KB2040-1, KB2040-2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_13_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_13_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| MOTOR1, MOTOR2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| MPM3601 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| TFT0 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_11_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| DCJACK0 | DCBARRELPTH | DCJACK_2MM_PTH | Component family was inferred, but package size was not. |
| R1 | 2.2K | 0309_12 | Component family was inferred, but package size was not. |
| R2 | 2.2K | 0309_12 | Component family was inferred, but package size was not. |
| ROTARY0 | ENCODER_PLUS_SWITCH_PEC11_BOURNS | PEC11+SWITCH | PCB pad count or mounting type conflicts with the inferred part. |
| X1 | REMBRANDT-ELECTRONICS---JST-XH-CONNECTORS-V1-0_JST-XH-02-PIN-LONG-PAD | REMBRANDT-ELECTRONICS---JST-XH-CONNECTORS-V1-0_JST-XH-02-PACKAGE-LONG-PAD | No supported OOMP component family could be inferred. |
| X2 | REMBRANDT-ELECTRONICS---JST-XH-CONNECTORS-V1-0_JST-XH-02-PIN-LONG-PAD | REMBRANDT-ELECTRONICS---JST-XH-CONNECTORS-V1-0_JST-XH-02-PACKAGE-LONG-PAD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **117 DRC violations** (26 errors and 91 warnings) and **0 unconnected items**. 5 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit_Learning_System_Guides)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a60d16) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_learning_system_guides_tmc2209_camera_slider_pcb_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [drive](../../navigation/board_pattern/drive/README.md) / [stepper](../../navigation/board_pattern/drive/stepper/README.md) / [example_0008](../board_pattern_drive_stepper/example/example_0008/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="TMC2209 Camera Slider PCB modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [UART](../interface_digital_uart/example/example_0347/README.md) |

[Series resistor](#circuit-1) | [UART header](#circuit-2) | [SPI header](#circuit-3) | [GPIO header](#circuit-4) | [Power and data header](#circuit-5) | [Data only · JST XH](#circuit-6) | [Power](#circuit-7) | [Terminal](#circuit-8) | [Rotary encoder](#circuit-9)

<a name="circuit-1"></a>
### Series resistor · 2 × 2.2K

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Series resistor · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a60d16&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [series_resistor](../../navigation/functional_block/analog/series_resistor/README.md) / [example_0028](../functional_block_analog_series_resistor/example/example_0028/README.md) | R1 2.2K (unmatched) |
| [B2 · Series resistor · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a60d16&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [series_resistor](../../navigation/functional_block/analog/series_resistor/README.md) / [example_0029](../functional_block_analog_series_resistor/example/example_0029/README.md) | R2 2.2K (unmatched) |

<a name="circuit-2"></a>
### UART header · 2 × 10 pads · 2.54 mm · 13 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B3 · UART header · MOTOR1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a60d16&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0815](../functional_block_connector_header/example/example_0815/README.md)<br>MOTOR1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [MOTOR1 HEADER-1X10](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |
| [B4 · UART header · MOTOR2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a60d16&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0816](../functional_block_connector_header/example/example_0816/README.md)<br>MOTOR2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [MOTOR2 HEADER-1X10](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |
| [B6 · UART header · KB2040-1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a60d16&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0818](../functional_block_connector_header/example/example_0818/README.md)<br>KB2040-1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [KB2040-1 HEADER-1X13](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_13_pin) |

<a name="circuit-3"></a>
### SPI header · TFT0 · 11 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B5 · SPI header · TFT0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a60d16&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0817](../functional_block_connector_header/example/example_0817/README.md)<br>TFT0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | [TFT0 HEADER-1X11](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) |

<a name="circuit-4"></a>
### GPIO header · KB2040-2 · 13 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B7 · GPIO header · KB2040-2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a60d16&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0819](../functional_block_connector_header/example/example_0819/README.md)<br>KB2040-2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [KB2040-2 HEADER-1X13](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_13_pin) |

<a name="circuit-5"></a>
### Power and data header · MPM3601 · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Power and data header · MPM3601](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a60d16&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0820](../functional_block_connector_header/example/example_0820/README.md)<br>MPM3601 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [MPM3601 HEADER-1X4](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-6"></a>
### Data only · JST XH · 2 × 2 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Data only · JST XH · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a60d16&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [example_0049](../functional_block_connector_jst/example/example_0049/README.md)<br>X1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [jst](../../navigation/functional_block/connector/data/jst/README.md) / [xh](../../navigation/functional_block/connector/data/jst/xh/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/jst/xh/2_54_mm/README.md) | X1 REMBRANDT-ELECTRONICS---JST-XH-CONNECTORS-V1-0_JST-XH-02-PIN-LONG-PAD (unmatched) |
| [B10 · Data only · JST XH · X2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a60d16&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [example_0050](../functional_block_connector_jst/example/example_0050/README.md)<br>X2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [jst](../../navigation/functional_block/connector/data/jst/README.md) / [xh](../../navigation/functional_block/connector/data/jst/xh/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/jst/xh/2_54_mm/README.md) | X2 REMBRANDT-ELECTRONICS---JST-XH-CONNECTORS-V1-0_JST-XH-02-PIN-LONG-PAD (unmatched) |

<a name="circuit-7"></a>
### Power · DCJACK0 · DCBARRELPTH

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Power · DCJACK0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a60d16&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [example_0008](../functional_block_connector_power/example/example_0008/README.md) | DCJACK0 DCBARRELPTH (unmatched) |

<a name="circuit-8"></a>
### Terminal · 2 × 1X2-3.5MM

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Terminal · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a60d16&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0095](../functional_block_connector_terminal/example/example_0095/README.md) | [J1 1X2-3.5MM](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B13 · Terminal · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a60d16&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0095](../functional_block_connector_terminal/example/example_0095/README.md) | [J2 1X2-3.5MM](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-9"></a>
### Rotary encoder · ROTARY0 · ENCODER_PLUS_SWITCH_PEC11_BOURNS

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Rotary encoder · ROTARY0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a60d16&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [rotary_encoder](../../navigation/functional_block/input/rotary_encoder/README.md) / [example_0007](../functional_block_input_rotary_encoder/example/example_0007/README.md) | ROTARY0 ENCODER_PLUS_SWITCH_PEC11_BOURNS (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Module carrier with no winding connections. MOTOR1/2 each route a single RX node and a separate TX resistor. EN_1, EN_2, LIT and MPM_EN are singletons.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

14 blocks · 83 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [MOTOR1](oomp_normalized/presentation/functional_blocks.html#B3) | Motor module serial | Pin 2 shares RX with KB2040-1 and reaches TX via 2.2k R1. EN_1 has no peer. Pins 3–8 open. |
| [MOTOR2](oomp_normalized/presentation/functional_blocks.html#B4) | Motor module serial | Pin 2 shares RX_2 with KB2040-1 and reaches TX_2 via 2.2k R2. EN_2 has no peer. Pins 3–8 open. |
| [TFT0](oomp_normalized/presentation/functional_blocks.html#B5) | TFT serial and control | MO, SCK and CS reach KB2040-2. DC and RST reach KB2040-1. LIT has no peer. Pin 11 is +3V3. |
| [KB2040-1](oomp_normalized/presentation/functional_blocks.html#B6) | Encoder and motor serial | ENC_A, ENC_B and button reach ROTARY0. Two TX/RX pairs join via R1 and R2. DC and RST reach TFT0. |
| [KB2040-2](oomp_normalized/presentation/functional_blocks.html#B7) | Display and auxiliary I/O | CS, MO and SCK reach TFT0. A2/A3 reach X2/X1. D- has no peer. +5V and +3V3 are separate. |
| [MPM3601](oomp_normalized/presentation/functional_blocks.html#B8) | Regulator module | VCC reaches the barrel and J1/J2. +5V reaches KB2040-2. MPM_EN has no peer. |
<!-- catalogue-blocks:end -->
