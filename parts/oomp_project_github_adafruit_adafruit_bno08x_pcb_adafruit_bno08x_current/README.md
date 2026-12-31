# Adafruit_BNO08x

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_bno08x_pcb_adafruit_bno08x_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_bno08x_pcb_adafruit_bno08x_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **21 of 24 eligible references (87.5%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 43 other references. The PCB contains 32 footprints. The last render placed 16 component models. Check model coverage for Q2, X1, U3, U1. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C4, C5 | 3 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C3 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C6, C7 | 2 | [`electronic_capacitor_0603_22_pico_farad`](https://oom.lt/electronic_capacitor_0603_22_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| CONN3, CONN4 | 2 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| Q2 | 1 | [`electronic_transistor_sot_363_6_mosfet_n_channel_dual`](https://oom.lt/electronic_transistor_sot_363_6_mosfet_n_channel_dual) | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| R2, R3, R4 | 3 | [`electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin`](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | placed |
| U2 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$1, U$17, U$19, U$21 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U1 | BNO080 | BNO080 | No supported OOMP component family could be inferred. |
| U3 | 74AHC4050 | TSSOP16 | No supported OOMP component family could be inferred. |
| X1 | 32.768 | XTAL3215 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **203 DRC violations** (38 errors and 165 warnings) and **28 unconnected items**. 6 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-BNO08x-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=768ce9) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_bno08x_pcb_adafruit_bno08x_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [motion](../../navigation/board_pattern/sensor/motion/README.md) / [orientation](../../navigation/board_pattern/sensor/motion/orientation/README.md) / [example_0003](../board_pattern_sensor_motion_orientation/example/example_0003/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit BNO08x modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0481/README.md) · [SPI](../interface_digital_spi/example/example_0213/README.md) · [UART](../interface_digital_uart/example/example_0251/README.md) |
| [Connector standard](../connector_standard/README.md) | [STEMMA QT](../connector_standard_i2c_stemma_qt/example/example_0124/README.md) |
| [Component role](../component_role/README.md) | [Indicator LED](../component_role_indicator_led/example/example_0423/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0272/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0431/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0287/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0372/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[I²C · JST SH](#circuit-1) | [Resistor network](#circuit-2) | [I²C level shift](#circuit-3) | [Linear regulator](#circuit-4) | [Motion sensor](#circuit-5) | [Capacitor](#circuit-6) | [Crystal](#circuit-7) | [Strap](#circuit-8) | [Data only header](#circuit-9) | [Status](#circuit-10) | [74hc4050](#circuit-11) | [3.3V rail bypass](#circuit-12)

<a name="circuit-1"></a>
### I²C · JST SH · CONN3 · 4 pads · 1 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · I²C · JST SH · CONN3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=768ce9&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [stemma_qt](../../navigation/functional_block/connector/i2c/stemma_qt/README.md) / [example_0092](../functional_block_connector_i2c_stemma_qt/example/example_0092/README.md)<br>CONN3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [sh](../../navigation/functional_block/connector/i2c/jst/sh/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md)<br>CONN4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [sh](../../navigation/functional_block/connector/i2c/jst/sh/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [CONN3 STEMMA_I2C_QT](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [CONN4 STEMMA_I2C_QT](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [JP1 HEADER-1X670MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-2"></a>
### Resistor network · 3 × 10K

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Resistor network · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=768ce9&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0136](../functional_block_configuration_resistor_network/example/example_0136/README.md) | [R2 10K](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) |
| [B3 · Resistor network · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=768ce9&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0137](../functional_block_configuration_resistor_network/example/example_0137/README.md) | [R3 10K](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) |
| [B4 · Resistor network · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=768ce9&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0138](../functional_block_configuration_resistor_network/example/example_0138/README.md) | [R4 10K](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) |

<a name="circuit-3"></a>
### I²C level shift · Q2 · BSS138

The MOSFET circuit connects signals that use different logic voltages.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · I²C level shift · Q2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=768ce9&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [dual_i2c](../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) / [example_0025](../functional_block_level_translation_mosfet_dual_i2c/example/example_0025/README.md) | [Q2 BSS138](https://oom.lt/electronic_transistor_sot_363_6_mosfet_n_channel_dual) |

<a name="circuit-4"></a>
### Linear regulator · U2 · AP2112K-3.3

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=768ce9&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) / [example_0040](../functional_block_power_supply_linear_regulator_ap2112k/example/example_0040/README.md)<br>↳ Input bypass · C2 10uF · VCC to GND<br>↳ Output bypass · C3 10uF · 3.3V to GND | [U2 AP2112K-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) · [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-5"></a>
### Motion sensor · U1 · BNO080

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Motion sensor · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=768ce9&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [motion](../../navigation/functional_block/sensor/motion/README.md) / [bno080](../../navigation/functional_block/sensor/motion/bno080/README.md) / [example_0001](../functional_block_sensor_motion_bno080/example/example_0001/README.md)<br>↳ Local bypass · C1 0.1uF · 3.3V to GND (inferred, 2.38 mm) | U1 BNO080 (unmatched) |
| [B17 · Local bypass for U1 (inferred) · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=768ce9&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0624](../functional_block_power_supply_bypass/example/example_0624/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-6"></a>
### Capacitor · 2 × 22pF · 0.1uF

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Capacitor · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=768ce9&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0238](../functional_block_analog_capacitor/example/example_0238/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B9 · Capacitor · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=768ce9&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0240](../functional_block_analog_capacitor/example/example_0240/README.md) | [C6 22pF](https://oom.lt/electronic_capacitor_0603_22_pico_farad) |
| [B10 · Capacitor · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=768ce9&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0239](../functional_block_analog_capacitor/example/example_0239/README.md) | [C7 22pF](https://oom.lt/electronic_capacitor_0603_22_pico_farad) |

<a name="circuit-7"></a>
### Crystal · X1 · 32.768

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Crystal · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=768ce9&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0032](../functional_block_clock_crystal/example/example_0032/README.md) | X1 32.768 (unmatched) |

<a name="circuit-8"></a>
### Strap · PS0 · PS1

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Strap · SJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=768ce9&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0162](../functional_block_configuration_strap/example/example_0162/README.md) | SJ2 PS0 (unmatched) |
| [B13 · Strap · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=768ce9&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0163](../functional_block_configuration_strap/example/example_0163/README.md) | SJ1 PS1 (unmatched) |

<a name="circuit-9"></a>
### Data only header · JP2 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Data only header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=768ce9&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0581](../functional_block_connector_header/example/example_0581/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP2 HEADER-1X670MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-10"></a>
### Status · D1 · GREEN

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Status · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=768ce9&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0153](../functional_block_indicator_status/example/example_0153/README.md) | [D1 GREEN](https://oom.lt/electronic_led_0603_green) |

<a name="circuit-11"></a>
### 74hc4050 · U3 · 74AHC4050

| Circuit and taxonomy | Components |
|---|---|
| [B16 · 74hc4050 · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=768ce9&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [74hc4050](../../navigation/functional_block/level_translation/integrated/74hc4050/README.md) / [example_0019](../functional_block_level_translation_integrated_74hc4050/example/example_0019/README.md) | U3 74AHC4050 (unmatched) |

<a name="circuit-12"></a>
### 3.3V rail bypass · C5 · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B18 · 3.3V rail bypass · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=768ce9&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0624](../functional_block_power_supply_bypass/example/example_0624/README.md) | [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

18 blocks · 114 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
