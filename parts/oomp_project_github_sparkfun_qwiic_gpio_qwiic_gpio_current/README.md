# Hardware/Qwiic_GPIO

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

OOMP matched **15 of 22 eligible references (68.2%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 74 other references. The PCB contains 69 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C4 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H1, H2, JP3, JP4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J7 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J9 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R4, R5 | 5 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | CONN_04LATCH | LATCHTERMINAL-5MM-4 | Component family was inferred, but package size was not. |
| J2 | QWIIC | JST04_1MM_RA | JST SH match requires a compatible mating direction, signal pads and mounting tabs. |
| J4 | QWIIC | JST04_1MM_RA | JST SH match requires a compatible mating direction, signal pads and mounting tabs. |
| J5 | CONN_04LATCH | LATCHTERMINAL-5MM-4 | Component family was inferred, but package size was not. |
| J6 | CONN_04LATCH | LATCHTERMINAL-5MM-4 | Component family was inferred, but package size was not. |
| J8 | CONN_04LATCH | LATCHTERMINAL-5MM-4 | Component family was inferred, but package size was not. |
| U3 | TCA9534 | 16SOIC | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Qwiic_GPIO)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb13ba) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_qwiic_gpio_qwiic_gpio_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [io_expander](../../navigation/board_pattern/interface/io_expander/README.md) / [example_0008](../board_pattern_interface_io_expander/example/example_0008/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Qwiic GPIO modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0762/README.md) |
| [Connector standard](../connector_standard/README.md) | [Qwiic](../connector_standard_i2c_qwiic/example/example_0184/README.md) |
| [Component role](../component_role/README.md) | [Address strap](../component_role_communication_i2c_address_strap/example/example_0115/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0616/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0687/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0686/README.md) |

[Io expander](#circuit-1) | [Output pullup](#circuit-2) | [I²C · JST](#circuit-3) | [Pullups · I²C](#circuit-4) | [Indicator](#circuit-5) | [Address bias](#circuit-6) | [Address](#circuit-7) | [Data only header](#circuit-8) | [Terminal](#circuit-9)

<a name="circuit-1"></a>
### Io expander · U3 · TCA9534

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Io expander · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb13ba&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [io_expander](../../navigation/functional_block/communication/io_expander/README.md) / [tca9534](../../navigation/functional_block/communication/io_expander/tca9534/README.md) / [example_0001](../functional_block_communication_io_expander_tca9534/example/example_0001/README.md)<br>↳ Local bypass · C4 0.1uF · 3.3V to GND | U3 TCA9534 (unmatched) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-2"></a>
### Output pullup · R6 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Output pullup · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb13ba&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [output_pullup](../../navigation/functional_block/configuration/output_pullup/README.md) / [example_0011](../functional_block_configuration_output_pullup/example/example_0011/README.md) | [R6 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · INT0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |

<a name="circuit-3"></a>
### I²C · JST · J2 · 4 pads · 1 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · I²C · JST · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb13ba&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [example_0153](../functional_block_connector_i2c_qwiic/example/example_0153/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/1_mm/README.md)<br>J4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/1_mm/README.md)<br>J9 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | J2 QWIIC (unmatched) · J4 QWIIC (unmatched) · [J9 CONN_041X04_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-4"></a>
### Pullups · I²C · R2 · 2.2k

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Pullups · I²C · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb13ba&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0288](../functional_block_communication_i2c_pullups/example/example_0288/README.md) | [R2 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · [R4 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · I2C0 JUMPER-SMT_3_2-NC_TRACE_SILK (unmatched) |

<a name="circuit-5"></a>
### Indicator · D1 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Indicator · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb13ba&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0362](../functional_block_indicator_status_power/example/example_0362/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R7 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · PWR0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |

<a name="circuit-6"></a>
### Address bias · 3 × 2.2k

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Address bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb13ba&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address_bias](../../navigation/functional_block/configuration/address_bias/README.md) / [example_0087](../functional_block_configuration_address_bias/example/example_0087/README.md) | [R1 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) |
| [B7 · Address bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb13ba&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address_bias](../../navigation/functional_block/configuration/address_bias/README.md) / [example_0088](../functional_block_configuration_address_bias/example/example_0088/README.md) | [R3 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) |
| [B8 · Address bias · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb13ba&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address_bias](../../navigation/functional_block/configuration/address_bias/README.md) / [example_0089](../functional_block_configuration_address_bias/example/example_0089/README.md) | [R5 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) |

<a name="circuit-7"></a>
### Address · 3 × JUMPER-SMT_2_NC_TRACE_SILK

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Address · ADR0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb13ba&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0239](../functional_block_configuration_address/example/example_0239/README.md) | ADR0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |
| [B10 · Address · ADR1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb13ba&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0240](../functional_block_configuration_address/example/example_0240/README.md) | ADR1 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |
| [B11 · Address · ADR2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb13ba&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0241](../functional_block_configuration_address/example/example_0241/README.md) | ADR2 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |

<a name="circuit-8"></a>
### Data only header · J7 · 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Data only header · J7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb13ba&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2484](../functional_block_connector_header/example/example_2484/README.md)<br>J7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [J7 CONN_01PTH_NO_SILK_YES_STOP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-9"></a>
### Terminal · 4 × CONN_04LATCH

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Terminal · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb13ba&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0225](../functional_block_connector_terminal/example/example_0225/README.md) | J1 CONN_04LATCH (unmatched) |
| [B14 · Terminal · J5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb13ba&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0226](../functional_block_connector_terminal/example/example_0226/README.md) | J5 CONN_04LATCH (unmatched) |
| [B15 · Terminal · J6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb13ba&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0227](../functional_block_connector_terminal/example/example_0227/README.md) | J6 CONN_04LATCH (unmatched) |
| [B16 · Terminal · J8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb13ba&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0228](../functional_block_connector_terminal/example/example_0228/README.md) | J8 CONN_04LATCH (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

SCL_PU1 connects via R2 to SDA and SDA_PU1 via R4 to SCL. J5 carries INT instead of 3.3V. Latching terminals are separate from headers.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

16 blocks · 76 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J9](oomp_normalized/presentation/functional_blocks.html#B3) | Expander bus | SCL and SDA reach U3 and both Qwiic ports. I2C0 controls the pull-ups. |
| [J7](oomp_normalized/presentation/functional_blocks.html#B12) | Interrupt | INT goes to U3 and J5. R6 uses INT0 for pull-up selection. |
<!-- catalogue-blocks:end -->
