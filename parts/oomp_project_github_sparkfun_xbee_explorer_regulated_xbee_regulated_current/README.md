# Hardware/XBee-Regulated

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sparkfun_xbee_explorer_regulated_xbee_regulated_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **22 of 26 eligible references (84.6%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 28 other references. The PCB contains 33 footprints. The last render placed 16 component models. Check model coverage for U3, Q2, C3, Q1, U2, C1. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3 | 2 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| C2 | 1 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP2, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_11_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED1, LED2 | 2 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED3, LED4 | 2 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R3, R4, R5, R6, R7, R8, R11 | 8 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$5, U$9, U$10, U$11 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| Q1 | MOSFET-NCHANNELSMD | SOT23-3 | Component family was inferred, but package size was not. |
| Q2 | MOSFET-NCHANNELSMD | SOT23-3 | Component family was inferred, but package size was not. |
| U2 | XBEE-1B3 | XBEE-SMD | No supported OOMP component family could be inferred. |
| U3 | V_REG_LDOSMD | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/XBee_Explorer_Regulated)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=15f983) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_xbee_explorer_regulated_xbee_regulated_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [radio](../../navigation/board_pattern/radio/README.md) / [xbee](../../navigation/board_pattern/radio/xbee/README.md) / [example_0001](../board_pattern_radio_xbee/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="XBee Regulated modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0072/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0083/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0054/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0058/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0074/README.md) |

[Uart](#circuit-1) | [Activity](#circuit-2) | [Indicator](#circuit-3) | [Linear regulator](#circuit-4) | [Radio](#circuit-5) | [Strap](#circuit-6) | [GPIO header](#circuit-7) | [Power and data header](#circuit-8)

<a name="circuit-1"></a>
### Uart · 2 × MOSFET-NCHANNELSMD

The MOSFET circuit connects signals that use different logic voltages.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Uart · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=15f983&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [uart](../../navigation/functional_block/level_translation/mosfet/uart/README.md) / [example_0002](../functional_block_level_translation_mosfet_uart/example/example_0002/README.md) | Q1 MOSFET-NCHANNELSMD (unmatched) · [R5 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) · [R6 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) |
| [B2 · Uart · Q2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=15f983&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [uart](../../navigation/functional_block/level_translation/mosfet/uart/README.md) / [example_0003](../functional_block_level_translation_mosfet_uart/example/example_0003/README.md) | Q2 MOSFET-NCHANNELSMD (unmatched) · [R7 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) · [R8 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) |

<a name="circuit-2"></a>
### Activity · 2 × Green · Red

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Activity · LED3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=15f983&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0390](../functional_block_indicator_activity/example/example_0390/README.md) | [LED3 Green](https://oom.lt/electronic_led_0603_green) · [R3 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) |
| [B4 · Activity · LED4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=15f983&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0391](../functional_block_indicator_activity/example/example_0391/README.md) | [LED4 Green](https://oom.lt/electronic_led_0603_green) · [R4 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) |
| [B6 · Activity · LED2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=15f983&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0392](../functional_block_indicator_activity/example/example_0392/README.md) | [LED2 Red](https://oom.lt/electronic_led_0603_red) · [R1 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) |

<a name="circuit-3"></a>
### Indicator · LED1 · Red

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Indicator · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=15f983&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0172](../functional_block_indicator_status_power/example/example_0172/README.md) | [LED1 Red](https://oom.lt/electronic_led_0603_red) · [R11 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) |

<a name="circuit-4"></a>
### Linear regulator · U3 · V_REG_LDOSMD

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Linear regulator · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=15f983&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [example_0042](../functional_block_power_supply_linear_regulator/example/example_0042/README.md)<br>↳ Input bypass · C3 10uF · 5V to GND<br>↳ Output bypass · C1 10uF · 3.3V to GND<br>↳ Output bypass · C2 0.1uF · 3.3V to GND | U3 V_REG_LDOSMD (unmatched) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C1 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) · [C3 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |

<a name="circuit-5"></a>
### Radio · U2 · XBEE-1B3

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Radio · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=15f983&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [example_0010](../functional_block_communication_radio/example/example_0010/README.md) | U2 XBEE-1B3 (unmatched) |

<a name="circuit-6"></a>
### Strap · SJ1 · SOLDERJUMPERNO

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Strap · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=15f983&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0507](../functional_block_configuration_strap/example/example_0507/README.md) | SJ1 SOLDERJUMPERNO (unmatched) |

<a name="circuit-7"></a>
### GPIO header · 6 pads · 2.54 mm · 11 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B10 · GPIO header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=15f983&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1457](../functional_block_connector_header/example/example_1457/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP4 ARDUINO_SERIAL_PROGRAMPTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B12 · GPIO header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=15f983&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1459](../functional_block_connector_header/example/example_1459/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP3 M11PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) |

<a name="circuit-8"></a>
### Power and data header · JP2 · 11 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Power and data header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=15f983&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1458](../functional_block_connector_header/example/example_1458/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP2 M11PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Q1 links DIN to IN. Q2 links DOUT to OUT. SJ1 can couple DIO3 to RTS.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

12 blocks · 91 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
