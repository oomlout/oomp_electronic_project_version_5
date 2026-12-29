# Hardware/SparkFun_XMega100_Breakout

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

OOMP matched **24 of 25 eligible references (96.0%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 11 other references. The PCB contains 28 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C3, C4, C5, C6, C7, C8, C9, C10, C11, C13 | 10 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2, JP3, JP4, JP5 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP6, JP7, JP8, JP9 | 4 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP10, JP11 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_16_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0402_330_ohm`](https://oom.lt/electronic_resistor_0402_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U5, U6 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_13_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_13_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U1 | XMEGA-100SMD | TQFP-100-14X14MM | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/XMega100_Breakout)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=779999) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_xmega100_breakout_spark_fun_xmega100_breakout_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu](../../navigation/board_pattern/mcu/README.md) / [avr](../../navigation/board_pattern/mcu/avr/README.md) / [example_0032](../board_pattern_mcu_avr/example/example_0032/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun XMega100 Breakout modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0385/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0430/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0437/README.md) |

[Microcontroller](#circuit-1) | [Indicator](#circuit-2) | [GPIO header](#circuit-3)

<a name="circuit-1"></a>
### Microcontroller · U1 · XMEGA-100SMD

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Microcontroller · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=779999&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [xmega](../../navigation/functional_block/controller/microcontroller/xmega/README.md) / [example_0001](../functional_block_controller_microcontroller_xmega/example/example_0001/README.md)<br>↳ Local bypass · C10 0.1uF · VCC to GND<br>↳ Local bypass · C11 0.1uF · VCC to GND<br>↳ Local bypass · C13 0.1uF · AVCC to GND<br>↳ Local bypass · C3 0.1uF · AVCC to GND<br>↳ Local bypass · C4 0.1uF · VCC to GND<br>↳ Local bypass · C5 0.1uF · VCC to GND<br>↳ Local bypass · C6 0.1uF · VCC to GND<br>↳ Local bypass · C7 0.1uF · VCC to GND<br>↳ Local bypass · C8 0.1uF · VCC to GND<br>↳ Local bypass · C9 0.1uF · VCC to GND | U1 XMEGA-100SMD (unmatched) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C5 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C6 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C7 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C8 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C9 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C10 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C11 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C13 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-2"></a>
### Indicator · LED1 · Red

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=779999&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0343](../functional_block_indicator_status_power/example/example_0343/README.md) | [LED1 Red](https://oom.lt/electronic_led_0603_red) · [R1 330](https://oom.lt/electronic_resistor_0402_330_ohm) |

<a name="circuit-3"></a>
### GPIO header · 4 × 8 pads · 2.54 mm · 2 × 13 pads · 2.54 mm + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B3 · GPIO header · U6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=779999&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2133](../functional_block_connector_header/example/example_2133/README.md)<br>U6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [U6 BottomEdge](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_13_pin) |
| [B4 · GPIO header · U5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=779999&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2135](../functional_block_connector_header/example/example_2135/README.md)<br>U5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [U5 BottonInside](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_13_pin) |
| [B5 · GPIO header · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=779999&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2136](../functional_block_connector_header/example/example_2136/README.md)<br>JP6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP6 Left Port B](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B6 · GPIO header · JP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=779999&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2137](../functional_block_connector_header/example/example_2137/README.md)<br>JP7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP7 Left Port C](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B7 · GPIO header · JP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=779999&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2138](../functional_block_connector_header/example/example_2138/README.md)<br>JP8 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP8 Right Port H](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B8 · GPIO header · JP9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=779999&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2139](../functional_block_connector_header/example/example_2139/README.md)<br>JP9 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP9 Right Port J](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B9 · GPIO header · JP10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=779999&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2140](../functional_block_connector_header/example/example_2140/README.md)<br>JP10 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP10 TopEdge](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) |
| [B10 · GPIO header · JP11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=779999&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2134](../functional_block_connector_header/example/example_2134/README.md)<br>JP11 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP11 TopInside](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U1 is the XMEGA-100 footprint. PDI clock and data reach JP10. VCC and AVCC have distinct bypass banks. No specific speed or order code given.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

10 blocks · 214 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U6](oomp_normalized/presentation/functional_blocks.html#B3) | Ports D to F | Breaks out the odd U1 pins of PD, PE and PF with ground. |
| [U5](oomp_normalized/presentation/functional_blocks.html#B4) | Ports D to F | Breaks out the even U1 pins of PD, PE and PF with ground. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B5) | Port B | Direct access to U1 PB0 through PB7. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B6) | Port C | Direct access to U1 PC0 through PC7. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B7) | Port H | Direct access to U1 PH0 through PH7. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B8) | Port J | Direct access to U1 PJ0 through PJ7. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B9) | PDI and port A | PDI_CLK and PDI_DATA give programming access to U1 beside PA, PQ0/2, PR0 and ground. One open pad. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B10) | Port K and rails | Connect PK0-7, PQ1/3, PR1, VCC, AVCC and ground to U1. One open pad. |
<!-- catalogue-blocks:end -->
