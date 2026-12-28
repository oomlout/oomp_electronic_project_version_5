# Hardware/SparkFun_WiFly_Shield

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_wi_fly_shield_wifly_shield_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **17 of 24 eligible references (70.8%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 25 other references. The PCB contains 33 footprints. The last render placed 16 component models. Check model coverage for U4, S1, U1, C2, U3, R3, Q1, U2.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2 | 1 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| C3, C4 | 2 | [`electronic_capacitor_0402_18_pico_farad`](https://oom.lt/electronic_capacitor_0402_18_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED1 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED2 | 1 | [`electronic_led_0603_yellow`](https://oom.lt/electronic_led_0603_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED3 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED4 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1 | 1 | [`electronic_resistor_0402_22000_ohm`](https://oom.lt/electronic_resistor_0402_22000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2 | 1 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4, R5, R6, R7 | 4 | [`electronic_resistor_0402_220_ohm`](https://oom.lt/electronic_resistor_0402_220_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R8, R10 | 2 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R9 | 1 | [`electronic_resistor_0402_1000000_ohm`](https://oom.lt/electronic_resistor_0402_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| Q1 | 14.7456MHz | CRYSTAL-SMD-5X3 | Component family was inferred, but package size was not. |
| R3 | 49k | 0402-RES | The exact normalized component is not present in the OOMP parts directory. |
| S1 | TAC_SWITCHSMD | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| U1 | ARDUINO_SHIELD | DUEMILANOVE_SHIELD | No supported OOMP component family could be inferred. |
| U2 | WIFLY_GSX | WIFLY_GSX | No supported OOMP component family could be inferred. |
| U3 | SC16IS750 | QFN-24 | No supported OOMP component family could be inferred. |
| U4 | 3.3V | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/WiFly-Shield)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b7230) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_wi_fly_shield_wifly_shield_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [radio_shield](../../navigation/board_pattern/radio_shield/README.md) / [uart](../../navigation/board_pattern/radio_shield/uart/README.md) / [example_0003](../board_pattern_radio_shield_uart/example/example_0003/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="WiFly Shield modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [SPI](../interface_digital_spi/example/example_0268/README.md) · [UART](../interface_digital_uart/example/example_0325/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0502/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0562/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0372/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0486/README.md) |

**Still to verify** · Binary Eagle source. Exported schematic and copper only, original terminal groups unverified.

[Crystal](#circuit-1) | [Activity](#circuit-2) | [Linear regulator](#circuit-3) | [Rail bias](#circuit-4) | [Resistor](#circuit-5) | [Radio](#circuit-6) | [Uart](#circuit-7) | [Strap](#circuit-8) | [Arduino shield](#circuit-9) | [Switch](#circuit-10) | [Reset bias](#circuit-11)

<a name="circuit-1"></a>
### Crystal · Q1 · 14.7456MHz

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Crystal · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b7230&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0151](../functional_block_clock_crystal/example/example_0151/README.md) | Q1 14.7456MHz (unmatched) · [C3 18pF](https://oom.lt/electronic_capacitor_0402_18_pico_farad) · [C4 18pF](https://oom.lt/electronic_capacitor_0402_18_pico_farad) · [R9 1M](https://oom.lt/electronic_resistor_0402_1000000_ohm) |

<a name="circuit-2"></a>
### Activity · BLUE · GREEN + 2 more

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Activity · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b7230&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0748](../functional_block_indicator_activity/example/example_0748/README.md) | [LED1 BLUE](https://oom.lt/electronic_led_0603_blue) · [R4 220](https://oom.lt/electronic_resistor_0402_220_ohm) |
| [B3 · Activity · LED4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b7230&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0749](../functional_block_indicator_activity/example/example_0749/README.md) | [LED4 GREEN](https://oom.lt/electronic_led_0603_green) · [R7 220](https://oom.lt/electronic_resistor_0402_220_ohm) |
| [B4 · Activity · LED3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b7230&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0750](../functional_block_indicator_activity/example/example_0750/README.md) | [LED3 RED](https://oom.lt/electronic_led_0603_red) · [R6 220](https://oom.lt/electronic_resistor_0402_220_ohm) |
| [B5 · Activity · LED2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b7230&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0751](../functional_block_indicator_activity/example/example_0751/README.md) | [LED2 YELLOW](https://oom.lt/electronic_led_0603_yellow) · [R5 220](https://oom.lt/electronic_resistor_0402_220_ohm) |

<a name="circuit-3"></a>
### Linear regulator · U4 · 3.3V

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Linear regulator · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b7230&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [example_0097](../functional_block_power_supply_linear_regulator/example/example_0097/README.md)<br>↳ Output bypass · C1 0.1uF · 3.3V to GND<br>↳ Output bypass · C2 10uF · 3.3V to GND | U4 3.3V (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C2 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |

<a name="circuit-4"></a>
### Rail bias · 10k · 1k + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Rail bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b7230&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1640](../functional_block_analog_rail_bias/example/example_1640/README.md) | [R2 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B8 · Rail bias · R10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b7230&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1641](../functional_block_analog_rail_bias/example/example_1641/README.md) | [R10 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) |
| [B9 · Rail bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b7230&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1642](../functional_block_analog_rail_bias/example/example_1642/README.md) | R3 49k (unmatched) |

<a name="circuit-5"></a>
### Resistor · R1 · 22k

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Resistor · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b7230&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0994](../functional_block_analog_resistor/example/example_0994/README.md) | [R1 22k](https://oom.lt/electronic_resistor_0402_22000_ohm) |

<a name="circuit-6"></a>
### Radio · U2 · WIFLY_GSX

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Radio · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b7230&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [wifly](../../navigation/functional_block/communication/radio/wifly/README.md) / [example_0001](../functional_block_communication_radio_wifly/example/example_0001/README.md) | U2 WIFLY_GSX (unmatched) |

<a name="circuit-7"></a>
### Uart · U3 · SC16IS750

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Uart · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b7230&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [uart](../../navigation/functional_block/communication/uart/README.md) / [sc16is750](../../navigation/functional_block/communication/uart/sc16is750/README.md) / [example_0001](../functional_block_communication_uart_sc16is750/example/example_0001/README.md) | U3 SC16IS750 (unmatched) |

<a name="circuit-8"></a>
### Strap · 4 × JUMPER-2SMD-NO

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Strap · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b7230&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0845](../functional_block_configuration_strap/example/example_0845/README.md) | JP1 JUMPER-2SMD-NO (unmatched) |
| [B14 · Strap · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b7230&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0846](../functional_block_configuration_strap/example/example_0846/README.md) | JP2 JUMPER-2SMD-NO (unmatched) |
| [B15 · Strap · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b7230&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0847](../functional_block_configuration_strap/example/example_0847/README.md) | JP3 JUMPER-2SMD-NO (unmatched) |
| [B16 · Strap · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b7230&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0848](../functional_block_configuration_strap/example/example_0848/README.md) | JP4 JUMPER-2SMD-NO (unmatched) |

<a name="circuit-9"></a>
### Arduino shield · U1 · 28 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Arduino shield · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b7230&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino](../../navigation/functional_block/connector/arduino/README.md) / [example_0051](../functional_block_connector_arduino/example/example_0051/README.md)<br>U1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino_shield](../../navigation/functional_block/connector/arduino_shield/README.md) / [header](../../navigation/functional_block/connector/arduino_shield/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/README.md) / [multi_bank](../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | U1 ARDUINO_SHIELD (unmatched) |

<a name="circuit-10"></a>
### Switch · S1 · TAC_SWITCHSMD

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Switch · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b7230&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0625](../functional_block_input_switch/example/example_0625/README.md) | S1 TAC_SWITCHSMD (unmatched) |

<a name="circuit-11"></a>
### Reset bias · R8 · 1k

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Reset bias · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b7230&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0139](../functional_block_programming_reset_bias/example/example_0139/README.md) | [R8 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Binary originals. The SC16IS750 bridges to the WiFly module. Check the four sensor and PIO links before use.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

19 blocks · 151 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Binary Eagle source. Exported schematic and copper only, original terminal groups unverified.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U1](oomp_normalized/presentation/functional_blocks.html#B17) | Arduino radio interface | SPI clock and data accompany CS. RX and TX have no peers. Verify D7 and D8 separately. |
<!-- catalogue-blocks:end -->
