# Adafruit CAN Bus BFF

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

OOMP matched **12 of 16 eligible references (75.0%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 51 other references. The PCB contains 49 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C3 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C22, C23 | 2 | [`electronic_capacitor_0402_47_pico_farad`](https://oom.lt/electronic_capacitor_0402_47_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C24, C25 | 2 | [`electronic_capacitor_0402_22_pico_farad`](https://oom.lt/electronic_capacitor_0402_22_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R14 | 1 | [`electronic_resistor_0402_120_ohm`](https://oom.lt/electronic_resistor_0402_120_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R16, R17, R18 | 3 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | PESD1CAN_SOT23R | SOT23-R | Component family was inferred, but package size was not. |
| IC4 | MCP25625 | QFN28-ML_6X6MM | No supported OOMP component family could be inferred. |
| NEO0 | JST PH 3 | JSTPH3 | No supported OOMP component family could be inferred. |
| Y2 | 16MHz 12pF | CRYSTAL_2.5X2 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-CAN-Bus-BFF-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d66458) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_can_bus_bff_pcb_adafruit_can_bus_bff_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [can](../../navigation/board_pattern/interface/can/README.md) / [example_0003](../board_pattern_interface_can/example/example_0003/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit CAN Bus BFF modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0851/README.md) · [SPI](../interface_digital_spi/example/example_0375/README.md) · [CAN](../interface_industrial_can/example/example_0006/README.md) |
| [Component role](../component_role/README.md) | [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0303/README.md) |

[Crystal network](#circuit-1) | [Can](#circuit-2) | [Can](#circuit-3) | [Rail bias](#circuit-4) | [Can](#circuit-5) | [Signal link](#circuit-6) | [Strap](#circuit-7) | [Data only · JST PH](#circuit-8) | [Header](#circuit-9) | [+5V rail bypass](#circuit-10) | [Reset bias](#circuit-11)

<a name="circuit-1"></a>
### Crystal network · Y2 · 16MHz 12pF

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Crystal network · Y2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d66458&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal_network](../../navigation/functional_block/clock/crystal_network/README.md) / [example_0009](../functional_block_clock_crystal_network/example/example_0009/README.md) | Y2 16MHz 12pF (unmatched) · [C24 22pF](https://oom.lt/electronic_capacitor_0402_22_pico_farad) · [C25 22pF](https://oom.lt/electronic_capacitor_0402_22_pico_farad) |

<a name="circuit-2"></a>
### Can · R14 · 120

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Can · R14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d66458&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [can](../../navigation/functional_block/communication/can/README.md) / [termination](../../navigation/functional_block/communication/can/termination/README.md) / [example_0003](../functional_block_communication_can_termination/example/example_0003/README.md) | [R14 120](https://oom.lt/electronic_resistor_0402_120_ohm) · SJ3 SOLDERJUMPER_CLOSED (unmatched) |

<a name="circuit-3"></a>
### Can · D1 · PESD1CAN_SOT23R

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Can · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d66458&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [can](../../navigation/functional_block/protection/can/README.md) / [example_0002](../functional_block_protection_can/example/example_0002/README.md) | D1 PESD1CAN_SOT23R (unmatched) · [C22 47pF](https://oom.lt/electronic_capacitor_0402_47_pico_farad) · [C23 47pF](https://oom.lt/electronic_capacitor_0402_47_pico_farad) |

<a name="circuit-4"></a>
### Rail bias · 2 × 10K

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Rail bias · R16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d66458&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0594](../functional_block_analog_rail_bias/example/example_0594/README.md) | [R16 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B5 · Rail bias · R18](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d66458&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0595](../functional_block_analog_rail_bias/example/example_0595/README.md) | [R18 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |

<a name="circuit-5"></a>
### Can · IC4 · MCP25625

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Can · IC4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d66458&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [can](../../navigation/functional_block/communication/can/README.md) / [mcp25625](../../navigation/functional_block/communication/can/mcp25625/README.md) / [example_0001](../functional_block_communication_can_mcp25625/example/example_0001/README.md) | IC4 MCP25625 (unmatched) |

<a name="circuit-6"></a>
### Signal link · 2 × SOLDERJUMPER

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Signal link · SJ4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d66458&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [signal_link](../../navigation/functional_block/configuration/signal_link/README.md) / [example_0019](../functional_block_configuration_signal_link/example/example_0019/README.md) | SJ4 SOLDERJUMPER (unmatched) |
| [B8 · Signal link · SJ5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d66458&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [signal_link](../../navigation/functional_block/configuration/signal_link/README.md) / [example_0020](../functional_block_configuration_signal_link/example/example_0020/README.md) | SJ5 SOLDERJUMPER (unmatched) |

<a name="circuit-7"></a>
### Strap · SOLDERJUMPER · SOLDERJUMPER_CLOSED

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Strap · SJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d66458&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0343](../functional_block_configuration_strap/example/example_0343/README.md) | SJ2 SOLDERJUMPER (unmatched) |
| [B10 · Strap · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d66458&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0344](../functional_block_configuration_strap/example/example_0344/README.md) | SJ1 SOLDERJUMPER_CLOSED (unmatched) |

<a name="circuit-8"></a>
### Data only · JST PH · NEO0 · 3 pads · 2 mm

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Data only · JST PH · NEO0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d66458&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [can](../../navigation/functional_block/connector/can/README.md) / [example_0003](../functional_block_connector_can/example/example_0003/README.md)<br>NEO0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [jst](../../navigation/functional_block/connector/data/jst/README.md) / [ph](../../navigation/functional_block/connector/data/jst/ph/README.md) / [2_mm](../../navigation/functional_block/connector/data/jst/ph/2_mm/README.md) | NEO0 JST PH 3 (unmatched) |

<a name="circuit-9"></a>
### Header · 2 × HEADER-1X7_CASTEL

A header exposes board signals on a row or grid of contacts.

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d66458&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1083](../functional_block_connector_header/example/example_1083/README.md) | [JP1 HEADER-1X7_CASTEL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |
| [B13 · Header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d66458&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1084](../functional_block_connector_header/example/example_1084/README.md) | [JP3 HEADER-1X7_CASTEL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |

<a name="circuit-10"></a>
### +5V rail bypass · 10uF · 1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B14 · +5V rail bypass · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d66458&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0769](../functional_block_power_supply_bypass/example/example_0769/README.md) | [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B15 · +5V rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d66458&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0003](../functional_block_power_supply_bypass/example/example_0003/README.md) | [C4 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-11"></a>
### Reset bias · R17 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Reset bias · R17](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d66458&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0068](../functional_block_programming_reset_bias/example/example_0068/README.md) | [R17 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

IC4 joins TXCAN to TXD and RXCAN to RXD. SJ3 gates the 120 ohm R14 path. SJ4 and SJ5 link standby and interrupt.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

16 blocks · 95 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
