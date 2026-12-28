# Hardware/LilyPad_XBee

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

OOMP matched **8 of 12 eligible references (66.7%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 45 other references. The PCB contains 42 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C2 | 47uF | EIA3528 | Component family was inferred, but package size was not. |
| S1 | TAC_SWITCHSMD | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| U1 | XBEE-1B3 | XBEE-SMD | No supported OOMP component family could be inferred. |
| U2 | V_REG_LDOSMD | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/LilyPad_XBee)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ba2df0) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_lily_pad_xbee_lily_pad_xbee_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [radio](../../navigation/board_pattern/radio/README.md) / [xbee](../../navigation/board_pattern/radio/xbee/README.md) / [example_0004](../board_pattern_radio_xbee/example/example_0004/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Lily Pad XBee modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [UART](../interface_digital_uart/example/example_0391/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0612/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0682/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0427/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0457/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0596/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0240/README.md) |

[Activity](#circuit-1) | [Sew tabs](#circuit-2) | [Linear regulator](#circuit-3) | [Radio](#circuit-4) | [Strap](#circuit-5) | [UART header](#circuit-6) | [3.3V rail bypass](#circuit-7) | [Reset](#circuit-8)

<a name="circuit-1"></a>
### Activity · D1 · Status

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Activity · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ba2df0&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0819](../functional_block_indicator_activity/example/example_0819/README.md) | [D1 Status](https://oom.lt/electronic_led_0603_green) · [R2 330](https://oom.lt/electronic_resistor_0603_330_ohm) · [D2 Status](https://oom.lt/electronic_led_0603_red) · [R1 330](https://oom.lt/electronic_resistor_0603_330_ohm) · SJ1 SOLDERJUMPERNC2 (unmatched) |

<a name="circuit-2"></a>
### Sew tabs · GND0 · SEWTAP9

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Sew tabs · GND0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ba2df0&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [sew_tab](../../navigation/functional_block/connector/sew_tab/README.md) / [example_0047](../functional_block_connector_sew_tab/example/example_0047/README.md) | GND0 SEWTAP9 (unmatched) · U$30 SEWTAP9 (unmatched) · U$31 SEWTAP9 (unmatched) · U$32 SEWTAP9 (unmatched) · U$33 SEWTAP9 (unmatched) · U$34 SEWTAP9 (unmatched) · U$35 SEWTAP9 (unmatched) · U$36 SEWTAP9 (unmatched) · U$37 SEWTAP9 (unmatched) · U$38 SEWTAP9 (unmatched) · U$39 SEWTAP9 (unmatched) · U$4 SEWTAP9 (unmatched) · U$40 SEWTAP9 (unmatched) · U$41 SEWTAP9 (unmatched) · U$42 SEWTAP9 (unmatched) · U$43 SEWTAP9 (unmatched) · U$44 SEWTAP9 (unmatched) · U$45 SEWTAP9 (unmatched) · U$46 SEWTAP9 (unmatched) · U$47 SEWTAP9 (unmatched) · U$48 SEWTAP9 (unmatched) · U$51 SEWTAP9 (unmatched) |

<a name="circuit-3"></a>
### Linear regulator · U2 · V_REG_LDOSMD

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ba2df0&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [example_0104](../functional_block_power_supply_linear_regulator/example/example_0104/README.md)<br>↳ Input bypass · C4 1.0uF · VCC to GND<br>↳ Output bypass · C2 47uF · 3.3V to GND | U2 V_REG_LDOSMD (unmatched) · [C4 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · C2 47uF (unmatched) |

<a name="circuit-4"></a>
### Radio · U1 · XBEE-1B3

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Radio · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ba2df0&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [xbee](../../navigation/functional_block/communication/radio/xbee/README.md) / [example_0001](../functional_block_communication_radio_xbee/example/example_0001/README.md) | U1 XBEE-1B3 (unmatched) |

<a name="circuit-5"></a>
### Strap · SJ2 · SOLDERJUMPERNC2

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Strap · SJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ba2df0&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0920](../functional_block_configuration_strap/example/example_0920/README.md) | SJ2 SOLDERJUMPERNC2 (unmatched) |

<a name="circuit-6"></a>
### UART header · JP1 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B6 · UART header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ba2df0&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2595](../functional_block_connector_header/example/example_2595/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [JP1 ARDUINO_SERIAL_PROGRAMPTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-7"></a>
### 3.3V rail bypass · 0.1uF · 1.0uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · 3.3V rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ba2df0&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1169](../functional_block_power_supply_bypass/example/example_1169/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B8 · 3.3V rail bypass · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ba2df0&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1148](../functional_block_power_supply_bypass/example/example_1148/README.md) | [C3 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-8"></a>
### Reset · S1 · TAC_SWITCHSMD

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Reset · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ba2df0&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0193](../functional_block_programming_reset/example/example_0193/README.md) | S1 TAC_SWITCHSMD (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1 TXO drives U1 DIN and JP1 RXI receives U1 DOUT. SJ1 links both LED returns to ground. SJ2 links VREF to 3.3V on a RES pin.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

9 blocks · 77 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
