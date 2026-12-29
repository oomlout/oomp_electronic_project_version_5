# Adafruit NeoPXL8 M0 Wing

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

OOMP matched **17 of 23 eligible references (73.9%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 29 other references. The PCB contains 32 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3 | 3 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| IC3 | 1 | [`electronic_ic_power_management_charge_pump_regulated_converter_sot_23_6_diodes_incorporated_ap3602aktr_g1`](https://oom.lt/electronic_ic_power_management_charge_pump_regulated_converter_sot_23_6_diodes_incorporated_ap3602aktr_g1) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| JP1, JP2, JP3, JP5, JP6, JP7, JP8, JP10, JP11 | 9 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP9 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_9_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP12 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_array_4_x_0603_convex_100_ohm_8_pin`](https://oom.lt/electronic_resistor_array_4_x_0603_convex_100_ohm_8_pin) | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CN1 | RJ45_V_UNSH | RJ45_VERTICAL_UNSHIELDED | Component family was inferred, but package size was not. |
| CN2 | RJ45_V_UNSH | RJ45_VERTICAL_UNSHIELDED | Component family was inferred, but package size was not. |
| IC1 | 74VHCT125 | TSSOP14 | No supported OOMP component family could be inferred. |
| IC2 | 74VHCT125 | TSSOP14 | No supported OOMP component family could be inferred. |
| MS1 | FEATHERWING | FEATHERWING | No supported OOMP component family could be inferred. |
| NEO_OUT0 | HEADER-2X8 | 2X08 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-NeoPXL8-PCBs)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c7a1f) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_neo_pxl8_pcbs_adafruit_neo_pxl8_m0_wing_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [lighting](../../navigation/board_pattern/lighting/README.md) / [example_0023](../board_pattern_lighting/example/example_0023/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit Neo PXL8 M0 Wing modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0626/README.md) · [SPI](../interface_digital_spi/example/example_0270/README.md) · [UART](../interface_digital_uart/example/example_0327/README.md) |
| [Component role](../component_role/README.md) | [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0566/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0489/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Led data](#circuit-1) | [Charge pump](#circuit-2) | [Strap](#circuit-3) | [I²C header](#circuit-4) | [GPIO header](#circuit-5) | [GPIO header](#circuit-6) | [Data only header](#circuit-7) | [Power header](#circuit-8) | [Data only header](#circuit-9) | [Modular](#circuit-10) | [3.3V rail bypass](#circuit-11)

<a name="circuit-1"></a>
### Led data · 2 × 74VHCT125

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Led data · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c7a1f&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [led_data](../../navigation/functional_block/drive/led_data/README.md) / [example_0001](../functional_block_drive_led_data/example/example_0001/README.md) | IC1 74VHCT125 (unmatched) · [R2 100](https://oom.lt/electronic_resistor_array_4_x_0603_convex_100_ohm_8_pin) |
| [B2 · Led data · IC2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c7a1f&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [led_data](../../navigation/functional_block/drive/led_data/README.md) / [example_0002](../functional_block_drive_led_data/example/example_0002/README.md)<br>↳ Local bypass · C1 1uF · VCC to GND (inferred, 2.86 mm) | IC2 74VHCT125 (unmatched) · [R1 100](https://oom.lt/electronic_resistor_array_4_x_0603_convex_100_ohm_8_pin) |
| [B24 · Local bypass for IC2 (inferred) · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c7a1f&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0734](../functional_block_power_supply_bypass/example/example_0734/README.md) | [C1 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-2"></a>
### Charge pump · IC3 · AP3602

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Charge pump · IC3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c7a1f&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [charge_pump](../../navigation/functional_block/power_supply/charge_pump/README.md) / [example_0011](../functional_block_power_supply_charge_pump/example/example_0011/README.md) | [IC3 AP3602](https://oom.lt/electronic_ic_power_management_charge_pump_regulated_converter_sot_23_6_diodes_incorporated_ap3602aktr_g1) · [C3 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-3"></a>
### Strap · 5 × SOLDERJUMPER_2WAY

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Strap · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c7a1f&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0219](../functional_block_configuration_strap/example/example_0219/README.md) | SJ1 SOLDERJUMPER_2WAY (unmatched) |
| [B5 · Strap · SJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c7a1f&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0220](../functional_block_configuration_strap/example/example_0220/README.md) | SJ2 SOLDERJUMPER_2WAY (unmatched) |
| [B6 · Strap · SJ3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c7a1f&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0221](../functional_block_configuration_strap/example/example_0221/README.md) | SJ3 SOLDERJUMPER_2WAY (unmatched) |
| [B7 · Strap · SJ4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c7a1f&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0222](../functional_block_configuration_strap/example/example_0222/README.md) | SJ4 SOLDERJUMPER_2WAY (unmatched) |
| [B8 · Strap · SJ5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c7a1f&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0223](../functional_block_configuration_strap/example/example_0223/README.md) | SJ5 SOLDERJUMPER_2WAY (unmatched) |

<a name="circuit-4"></a>
### I²C header · MS1 · 30 pads

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B9 · I²C header · MS1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c7a1f&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [feather](../../navigation/functional_block/connector/feather/README.md) / [example_0017](../functional_block_connector_feather/example/example_0017/README.md)<br>MS1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) | MS1 FEATHERWING (unmatched) |

<a name="circuit-5"></a>
### GPIO header · 10 pads · 2.54 mm · 9 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B10 · GPIO header · JP12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c7a1f&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0751](../functional_block_connector_header/example/example_0751/README.md)<br>JP12 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP12 HEADER-1X10ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |
| [B20 · GPIO header · JP9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c7a1f&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0760](../functional_block_connector_header/example/example_0760/README.md)<br>JP9 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP9 HEADER-1X970MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) |

<a name="circuit-6"></a>
### GPIO header · 6 × 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B11 · GPIO header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c7a1f&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0752](../functional_block_connector_header/example/example_0752/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) | [JP1 HEADER-1X1ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B12 · GPIO header · JP10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c7a1f&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0753](../functional_block_connector_header/example/example_0753/README.md)<br>JP10 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) | [JP10 HEADER-1X1ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B13 · GPIO header · JP11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c7a1f&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0754](../functional_block_connector_header/example/example_0754/README.md)<br>JP11 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) | [JP11 HEADER-1X1ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B17 · GPIO header · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c7a1f&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0757](../functional_block_connector_header/example/example_0757/README.md)<br>JP6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) | [JP6 HEADER-1X1ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B18 · GPIO header · JP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c7a1f&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0758](../functional_block_connector_header/example/example_0758/README.md)<br>JP7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) | [JP7 HEADER-1X1ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B19 · GPIO header · JP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c7a1f&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0759](../functional_block_connector_header/example/example_0759/README.md)<br>JP8 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) | [JP8 HEADER-1X1ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-7"></a>
### Data only header · 2 × 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Data only header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c7a1f&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0755](../functional_block_connector_header/example/example_0755/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [JP2 HEADER-1X1ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B16 · Data only header · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c7a1f&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0756](../functional_block_connector_header/example/example_0756/README.md)<br>JP5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [JP5 HEADER-1X1ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-8"></a>
### Power header · JP3 · 1 pads

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Power header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c7a1f&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1112](../functional_block_connector_header/example/example_1112/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) | [JP3 HEADER-1X1ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-9"></a>
### Data only header · NEO_OUT0 · 2 × 8 · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Data only header · NEO_OUT0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c7a1f&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0761](../functional_block_connector_header/example/example_0761/README.md)<br>NEO_OUT0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/data/header/2_54_mm/dual_row/README.md) | NEO_OUT0 HEADER-2X8 (unmatched) |

<a name="circuit-10"></a>
### Modular · 2 × RJ45_V_UNSH

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Modular · CN1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c7a1f&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [modular](../../navigation/functional_block/connector/modular/README.md) / [example_0003](../functional_block_connector_modular/example/example_0003/README.md) | CN1 RJ45_V_UNSH (unmatched) |
| [B23 · Modular · CN2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c7a1f&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [modular](../../navigation/functional_block/connector/modular/README.md) / [example_0004](../functional_block_connector_modular/example/example_0004/README.md) | CN2 RJ45_V_UNSH (unmatched) |

<a name="circuit-11"></a>
### 3.3V rail bypass · C2 · 1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B25 · 3.3V rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c7a1f&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0752](../functional_block_power_supply_bypass/example/example_0752/README.md) | [C2 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

M0 uses five TCC links. CN1 and CN2 carry pixel signals with returns. IC3 uses C3 across its pump pins. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

25 blocks · 159 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [MS1](oomp_normalized/presentation/functional_blocks.html#B9) | Feather M0 pixel control | Check the five TCC links for signal selection before driving the parallel pixel channels. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B10) | Host SPI and GPIO | MOSI, MISO, SCK and A0–5 run to the Feather row. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B11) | Host G | G contact reaches MS1. Check the per-pin map for selection links. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B12) | Host TX | TX contact reaches MS1. Check the per-pin map for selection links. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B13) | Host RX | RX contact reaches MS1. Check the per-pin map for selection links. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B14) | Host RESET | RESET contact reaches MS1. Check the per-pin map for selection links. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B15) | Power rails | Shared contacts on 3.3V. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B16) | Host AREF | AREF contact reaches MS1. Check the per-pin map for selection links. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B17) | Host SDA | SDA contact reaches MS1. Check the per-pin map for selection links. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B18) | Host SCL | SCL contact reaches MS1. Check the per-pin map for selection links. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B19) | Host D5 | D5 contact reaches MS1. Check the per-pin map for selection links. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B20) | Host I/O and power | D6 and D9–13 share EN, USB and VBAT on MS1. |
| [NEO_OUT0](oomp_normalized/presentation/functional_blocks.html#B21) | Pixel outputs | NEO0–7 fan out from R2 and R1 to CN2 and CN1. |
<!-- catalogue-blocks:end -->
