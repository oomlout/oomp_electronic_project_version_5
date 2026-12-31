# Hardware/SparkFun_GPS_Evaluation_Board_GP-2106

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sparkfun_gps_evaluation_board_gp_2106_spark_fun_gps_evaluation_board_gp_2106_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **18 of 26 eligible references (69.2%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 29 other references. The PCB contains 33 footprints. The last render placed 11 component models. Check model coverage for U2, Q1, Q3, U1, S1, JP7, C4, R9, Q4, JP6, JP1, C2, Q2. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C4 | 2 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| C3 | 1 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1, JP7 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| JP2, JP3 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| LED1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2, R3, R4, R5, R6, R7, R8 | 8 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R9 | 1 | [`electronic_resistor_0402_0_27_ohm`](https://oom.lt/electronic_resistor_0402_0_27_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | unmatched |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| JP6 | FTDI_BASICPTH | FTDI_BASIC | No supported OOMP component family could be inferred. |
| Q1 | MOSFET-NCHANNELSMD | SOT23-3 | Component family was inferred, but package size was not. |
| Q2 | MOSFET-NCHANNELSMD | SOT23-3 | Component family was inferred, but package size was not. |
| Q3 | MOSFET-NCHANNELSMD | SOT23-3 | Component family was inferred, but package size was not. |
| Q4 | MOSFET-NCHANNELSMD | SOT23-3 | Component family was inferred, but package size was not. |
| S1 | SWITCH-MOMENTARY-2SMD | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| U1 | GP-2106 | GP-2106 | No supported OOMP component family could be inferred. |
| U2 | V_REG_LDOSMD2 | SC70 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/GPS_Evaluation_Board_GP-2106)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=55b93e) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_gps_evaluation_board_gp_2106_spark_fun_gps_evaluation_board_gp_2106_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [gnss](../../navigation/board_pattern/gnss/README.md) / [example_0015](../board_pattern_gnss/example/example_0015/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun GPS Evaluation Board GP 2106 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [UART](../interface_digital_uart/example/example_0185/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0269/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0304/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0200/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0215/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0272/README.md) |

[Gnss](#circuit-1) | [Activity](#circuit-2) | [Linear regulator](#circuit-3) | [Gnss](#circuit-4) | [Data only header](#circuit-5) | [Uart](#circuit-6) | [Switch](#circuit-7)

<a name="circuit-1"></a>
### Gnss · 4 × MOSFET-NCHANNELSMD

The MOSFET circuit connects signals that use different logic voltages.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Gnss · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=55b93e&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [gnss](../../navigation/functional_block/level_translation/mosfet/gnss/README.md) / [example_0001](../functional_block_level_translation_mosfet_gnss/example/example_0001/README.md) | Q1 MOSFET-NCHANNELSMD (unmatched) · [R1 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) · [R2 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B2 · Gnss · Q2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=55b93e&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [gnss](../../navigation/functional_block/level_translation/mosfet/gnss/README.md) / [example_0002](../functional_block_level_translation_mosfet_gnss/example/example_0002/README.md) | Q2 MOSFET-NCHANNELSMD (unmatched) · [R3 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) · [R4 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B3 · Gnss · Q3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=55b93e&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [gnss](../../navigation/functional_block/level_translation/mosfet/gnss/README.md) / [example_0003](../functional_block_level_translation_mosfet_gnss/example/example_0003/README.md) | Q3 MOSFET-NCHANNELSMD (unmatched) · [R5 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) · [R6 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B4 · Gnss · Q4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=55b93e&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [gnss](../../navigation/functional_block/level_translation/mosfet/gnss/README.md) / [example_0004](../functional_block_level_translation_mosfet_gnss/example/example_0004/README.md) | Q4 MOSFET-NCHANNELSMD (unmatched) · [R7 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) · [R8 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |

<a name="circuit-2"></a>
### Activity · LED1 · red

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Activity · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=55b93e&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0554](../functional_block_indicator_activity/example/example_0554/README.md) | [LED1 red](https://oom.lt/electronic_led_0603_red) · [R9 0.27](https://oom.lt/electronic_resistor_0402_0_27_ohm) · SJ1 SOLDERJUMPERTRACE (unmatched) |

<a name="circuit-3"></a>
### Linear regulator · U2 · V_REG_LDOSMD2

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=55b93e&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [example_0068](../functional_block_power_supply_linear_regulator/example/example_0068/README.md)<br>↳ Input bypass · C3 0.1uF · VCC to GND<br>↳ Input bypass · C4 10uF · VCC to GND<br>↳ Output bypass · C1 1uF · 1.8V to GND<br>↳ Output bypass · C2 10uF · 1.8V to GND | U2 V_REG_LDOSMD2 (unmatched) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C2 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) · [C4 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) · [C1 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |

<a name="circuit-4"></a>
### Gnss · U1 · GP-2106

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Gnss · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=55b93e&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [gnss](../../navigation/functional_block/communication/gnss/README.md) / [gp2106](../../navigation/functional_block/communication/gnss/gp2106/README.md) / [example_0001](../functional_block_communication_gnss_gp2106/example/example_0001/README.md) | U1 GP-2106 (unmatched) |

<a name="circuit-5"></a>
### Data only header · 2 × 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Data only header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=55b93e&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1864](../functional_block_connector_header/example/example_1864/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [JP1 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B9 · Data only header · JP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=55b93e&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1865](../functional_block_connector_header/example/example_1865/README.md)<br>JP7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [JP7 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-6"></a>
### Uart · JP6 · FTDI_BASICPTH

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Uart · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=55b93e&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [example_0017](../functional_block_connector_uart/example/example_0017/README.md) | JP6 FTDI_BASICPTH (unmatched) |

<a name="circuit-7"></a>
### Switch · S1 · SWITCH-MOMENTARY-2SMD

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Switch · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=55b93e&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0522](../functional_block_input_switch/example/example_0522/README.md) | S1 SWITCH-MOMENTARY-2SMD (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Q1 through Q4 translate RX, TX, ONOFF and 1PPS with gates tied to 1.8V. S1 pulls ONOFF low.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

11 blocks · 63 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
