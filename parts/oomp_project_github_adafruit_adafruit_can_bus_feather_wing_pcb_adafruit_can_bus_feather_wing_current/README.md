# Adafruit CAN Bus FeatherWing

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

OOMP matched **20 of 27 eligible references (74.1%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 59 other references. The PCB contains 52 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C12, C14 | 4 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5, C6 | 2 | [`electronic_capacitor_0603_47_pico_farad`](https://oom.lt/electronic_capacitor_0603_47_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C7, C8 | 2 | [`electronic_capacitor_0603_15_pico_farad`](https://oom.lt/electronic_capacitor_0603_15_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C10, C11, C22 | 3 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_16_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0603_120_ohm`](https://oom.lt/electronic_resistor_0603_120_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| SW1 | 1 | [`electronic_switch_tactile_surface_mount_ck_rkb2sjg250smtrlfs`](https://oom.lt/electronic_switch_tactile_surface_mount_ck_rkb2sjg250smtrlfs) | RKB2 contact map consistent, probable geometry. Representative family only. | awaiting render |
| U1 | 1 | [`electronic_ic_power_management_charge_pump_regulated_converter_sot_23_6_diodes_incorporated_ap3602aktr_g1`](https://oom.lt/electronic_ic_power_management_charge_pump_regulated_converter_sot_23_6_diodes_incorporated_ap3602aktr_g1) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | PESD1CAN | SOT23 | Component family was inferred, but package size was not. |
| IC1 | TJA1051T/3 | SOIC8_150MIL | No supported OOMP component family could be inferred. |
| IC2 | MCP2515/SO | SOIC18WIDE | No supported OOMP component family could be inferred. |
| MS1 | FEATHERWING_NODIM | FEATHERWING_NODIM | No supported OOMP component family could be inferred. |
| NEOPIX1 | 3.5mm | TERMBLOCK_1X3-3.5MM | No supported OOMP component family could be inferred. |
| X2 | DE-9 | M09D | No supported OOMP component family could be inferred. |
| Y1 | 16MHz 9pF | CRYSTAL_3.2X2.5 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-CAN-Bus-FeatherWing-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=772258) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_can_bus_feather_wing_pcb_adafruit_can_bus_feather_wing_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [can](../../navigation/board_pattern/interface/can/README.md) / [example_0002](../board_pattern_interface_can/example/example_0002/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit CAN Bus Feather Wing modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0486/README.md) · [SPI](../interface_digital_spi/example/example_0215/README.md) · [UART](../interface_digital_uart/example/example_0252/README.md) · [CAN](../interface_industrial_can/example/example_0004/README.md) |
| [Form factor](../form_factor/README.md) | [FeatherWing](../form_factor_feather_wing/example/example_0015/README.md) |
| [Component role](../component_role/README.md) | [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0276/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0436/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0376/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0150/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Crystal](#circuit-1) | [Charge pump](#circuit-2) | [Can bus](#circuit-3) | [Capacitor](#circuit-4) | [Rail bias](#circuit-5) | [Can bus](#circuit-6) | [Can bus](#circuit-7) | [Strap](#circuit-8) | [Can](#circuit-9) | [Power and data header](#circuit-10) | [GPIO header](#circuit-11) | [Data only header](#circuit-12) | [Terminal](#circuit-13) | [Switch](#circuit-14) | [5.0V rail bypass](#circuit-15) | [Transient suppression](#circuit-16)

<a name="circuit-1"></a>
### Crystal · Y1 · 16MHz 9pF

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Crystal · Y1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=772258&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0033](../functional_block_clock_crystal/example/example_0033/README.md) | Y1 16MHz 9pF (unmatched) · [C7 15pF](https://oom.lt/electronic_capacitor_0603_15_pico_farad) · [C8 15pF](https://oom.lt/electronic_capacitor_0603_15_pico_farad) |

<a name="circuit-2"></a>
### Charge pump · U1 · AP3602

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Charge pump · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=772258&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [charge_pump](../../navigation/functional_block/power_supply/charge_pump/README.md) / [example_0008](../functional_block_power_supply_charge_pump/example/example_0008/README.md)<br>↳ Input bypass · C2 10uF · 3.3V to GND (inferred, 3.49 mm) | [U1 AP3602](https://oom.lt/electronic_ic_power_management_charge_pump_regulated_converter_sot_23_6_diodes_incorporated_ap3602aktr_g1) · [C3 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |
| [B26 · Local bypass for U1 (inferred) · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=772258&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0671](../functional_block_power_supply_bypass/example/example_0671/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-3"></a>
### Can bus · R4 · 120

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Can bus · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=772258&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [can_bus](../../navigation/functional_block/communication/can_bus/README.md) / [termination](../../navigation/functional_block/communication/can_bus/termination/README.md) / [example_0001](../functional_block_communication_can_bus_termination/example/example_0001/README.md) | [R4 120](https://oom.lt/electronic_resistor_0603_120_ohm) · SJ3 SOLDERJUMPER_CLOSED (unmatched) |

<a name="circuit-4"></a>
### Capacitor · 2 × 47pF

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Capacitor · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=772258&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0241](../functional_block_analog_capacitor/example/example_0241/README.md) | [C5 47pF](https://oom.lt/electronic_capacitor_0603_47_pico_farad) |
| [B5 · Capacitor · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=772258&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0242](../functional_block_analog_capacitor/example/example_0242/README.md) | [C6 47pF](https://oom.lt/electronic_capacitor_0603_47_pico_farad) |

<a name="circuit-5"></a>
### Rail bias · 2 × 10K

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Rail bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=772258&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0332](../functional_block_analog_rail_bias/example/example_0332/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B7 · Rail bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=772258&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0333](../functional_block_analog_rail_bias/example/example_0333/README.md) | [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-6"></a>
### Can bus · IC2 · MCP2515/SO

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Can bus · IC2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=772258&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [can_bus](../../navigation/functional_block/communication/can_bus/README.md) / [mcp2515](../../navigation/functional_block/communication/can_bus/mcp2515/README.md) / [example_0001](../functional_block_communication_can_bus_mcp2515/example/example_0001/README.md) | IC2 MCP2515/SO (unmatched) |

<a name="circuit-7"></a>
### Can bus · IC1 · TJA1051T/3

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Can bus · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=772258&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [can_bus](../../navigation/functional_block/communication/can_bus/README.md) / [tja1051](../../navigation/functional_block/communication/can_bus/tja1051/README.md) / [example_0001](../functional_block_communication_can_bus_tja1051/example/example_0001/README.md)<br>↳ Local bypass · C11 0.1uF · 3.3V to GND (inferred, 1.18 mm)<br>↳ Local bypass · C14 10uF · 3.3V to GND (inferred, 2.25 mm) | IC1 TJA1051T/3 (unmatched) |
| [B21 · Local bypass for IC1 (inferred) · C11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=772258&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0633](../functional_block_power_supply_bypass/example/example_0633/README.md) | [C11 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B25 · Local bypass for IC1 (inferred) · C14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=772258&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0671](../functional_block_power_supply_bypass/example/example_0671/README.md) | [C14 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-8"></a>
### Strap · 3 × SOLDERJUMPER_CLOSED

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Strap · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=772258&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0173](../functional_block_configuration_strap/example/example_0173/README.md) | SJ1 SOLDERJUMPER_CLOSED (unmatched) |
| [B11 · Strap · SJ5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=772258&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0174](../functional_block_configuration_strap/example/example_0174/README.md) | SJ5 SOLDERJUMPER_CLOSED (unmatched) |
| [B12 · Strap · SJ6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=772258&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0175](../functional_block_configuration_strap/example/example_0175/README.md) | SJ6 SOLDERJUMPER_CLOSED (unmatched) |

<a name="circuit-9"></a>
### Can · X2 · DE-9

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Can · X2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=772258&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [can](../../navigation/functional_block/connector/can/README.md) / [example_0002](../functional_block_connector_can/example/example_0002/README.md) | X2 DE-9 (unmatched) |

<a name="circuit-10"></a>
### Power and data header · MS1 · 30 pads

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Power and data header · MS1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=772258&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [feather](../../navigation/functional_block/connector/feather/README.md) / [example_0008](../functional_block_connector_feather/example/example_0008/README.md)<br>MS1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) | MS1 FEATHERWING_NODIM (unmatched) |

<a name="circuit-11"></a>
### GPIO header · 12 pads · 2.54 mm · 16 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B15 · GPIO header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=772258&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0594](../functional_block_connector_header/example/example_0594/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP2 HEADER-1X12](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |
| [B16 · GPIO header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=772258&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0595](../functional_block_connector_header/example/example_0595/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP1 HEADER-1X16ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) |

<a name="circuit-12"></a>
### Data only header · JP4 · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Data only header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=772258&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0596](../functional_block_connector_header/example/example_0596/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP4 HEADER-1X4ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-13"></a>
### Terminal · NEOPIX1 · 3.5mm

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Terminal · NEOPIX1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=772258&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0068](../functional_block_connector_terminal/example/example_0068/README.md) | NEOPIX1 3.5mm (unmatched) |

<a name="circuit-14"></a>
### Switch · SW1 · RKB2

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Switch · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=772258&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0187](../functional_block_input_switch/example/example_0187/README.md) | [SW1 RKB2](https://oom.lt/electronic_switch_tactile_surface_mount_ck_rkb2sjg250smtrlfs) |

<a name="circuit-15"></a>
### 5.0V rail bypass · 2 × 0.1uF · 2 × 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B20 · 5.0V rail bypass · C10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=772258&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0476](../functional_block_power_supply_bypass/example/example_0476/README.md) | [C10 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B22 · 5.0V rail bypass · C22](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=772258&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0476](../functional_block_power_supply_bypass/example/example_0476/README.md) | [C22 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B23 · 5.0V rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=772258&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0425](../functional_block_power_supply_bypass/example/example_0425/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B24 · 5.0V rail bypass · C12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=772258&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0425](../functional_block_power_supply_bypass/example/example_0425/README.md) | [C12 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-16"></a>
### Transient suppression · D1 · PESD1CAN

| Circuit and taxonomy | Components |
|---|---|
| [B27 · Transient suppression · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=772258&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [transient_suppression](../../navigation/functional_block/protection/transient_suppression/README.md) / [example_0003](../functional_block_protection_transient_suppression/example/example_0003/README.md) | D1 PESD1CAN (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Check TJA1051T/3 vs TCAN1051V. NEOPIX1 carries CAN. SJ3 selects termination. Right corners differ by 0.127 mm.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

27 blocks · 151 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [MS1](oomp_normalized/presentation/functional_blocks.html#B14) | Feather CAN controller | SPI clock and data accompany CAN_CS_DEFAULT and CAN_INT_DEFAULT on the controller side. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B15) | Feather bus row | SCL and SDA share the host row with GPIO, EN, USB and VBAT. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B16) | Feather signal row | SCK, MOSI, MISO, RX and TX share the host row with GPIO and reset. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B17) | CAN control | CAN_CS, CAN_RESET and CAN_INT reach IC2. SILENT reaches IC1. |
<!-- catalogue-blocks:end -->
