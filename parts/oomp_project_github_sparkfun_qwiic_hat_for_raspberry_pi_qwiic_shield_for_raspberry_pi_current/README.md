# Hardware/Qwiic Shield for RaspberryPi

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sparkfun_qwiic_hat_for_raspberry_pi_qwiic_shield_for_raspberry_pi_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **11 of 13 eligible references (84.6%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 29 other references. The PCB contains 22 footprints. The last render placed 7 component models. Check model coverage for U2, J7, J1, J6, U3, J8.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J1, J6, J7, J8 | 4 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Right-angle Qwiic footprint matches four JST SH contacts and both mounting tabs. | placement_review |
| J2, J12 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J3, J5 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U2 | 3.3V/600mA | SOT23-5 | No supported OOMP component family could be inferred. |
| U3 | RASPBERRY_PI_40BTM-NOHOLES | RASPBERRY_PI_SHIELD_BOTTOM_ENTRY_NOHOLES | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Qwiic_Hat_for_Raspberry_Pi)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3e212d) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_qwiic_hat_for_raspberry_pi_qwiic_shield_for_raspberry_pi_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [i2c](../../navigation/board_pattern/interface/i2c/README.md) / [example_0021](../board_pattern_interface_i2c/example/example_0021/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Qwiic Shield for Raspberry Pi modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0257/README.md) · [SPI](../interface_digital_spi/example/example_0107/README.md) · [UART](../interface_digital_uart/example/example_0136/README.md) |
| [Connector standard](../connector_standard/README.md) | [Raspberry Pi 40-pin](../connector_standard_expansion_raspberry_pi_40_pin/example/example_0010/README.md) · [Qwiic](../connector_standard_i2c_qwiic/example/example_0064/README.md) |
| [Component role](../component_role/README.md) | [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0148/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0151/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0197/README.md) |

[Qwiic · I²C](#circuit-1) | [Linear regulator](#circuit-2) | [UART header](#circuit-3) | [SPI header](#circuit-4) | [Power header](#circuit-5) | [GPIO header](#circuit-6) | [GPIO header](#circuit-7)

<a name="circuit-1"></a>
### Qwiic · I²C · J1 · Qwiic Right Angle

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Qwiic · I²C · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3e212d&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [example_0061](../functional_block_connector_i2c_qwiic/example/example_0061/README.md)<br>J12 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [J1 Qwiic Right Angle](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J6 Qwiic Right Angle](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J7 Qwiic Right Angle](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J8 Qwiic Right Angle](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J12 CONN_021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-2"></a>
### Linear regulator · U2 · 3.3V/600mA

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3e212d&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) / [example_0096](../functional_block_power_supply_linear_regulator_ap2112k/example/example_0096/README.md)<br>↳ Input bypass · C1 1.0uF · 5V to GND<br>↳ Output bypass · C3 1.0uF · 3.3V to GND | U2 3.3V/600mA (unmatched) · [C1 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C3 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-3"></a>
### UART header · J2 · 2 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B3 · UART header · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3e212d&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1693](../functional_block_connector_header/example/example_1693/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [J2 CONN_021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-4"></a>
### SPI header · J3 · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B4 · SPI header · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3e212d&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1694](../functional_block_connector_header/example/example_1694/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | [J3 CONN_041X04_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-5"></a>
### Power header · J5 · 4 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Power header · J5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3e212d&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1695](../functional_block_connector_header/example/example_1695/README.md)<br>J5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [J5 CONN_041X04_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-6"></a>
### GPIO header · J4 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B6 · GPIO header · J4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3e212d&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1696](../functional_block_connector_header/example/example_1696/README.md)<br>J4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [J4 CONN_06NO_SILK_FEMALE_PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-7"></a>
### GPIO header · U3 · 40 pads

| Circuit and taxonomy | Components |
|---|---|
| [B7 · GPIO header · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3e212d&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [host](../../navigation/functional_block/connector/host/README.md) / [raspberry_pi](../../navigation/functional_block/connector/host/raspberry_pi/README.md) / [example_0024](../functional_block_connector_host_raspberry_pi/example/example_0024/README.md)<br>U3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) | U3 RASPBERRY_PI_40BTM-NOHOLES (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U2 supplies the local 3.3V rail. J12 shares the Pi I²C signals with the Qwiic ports. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

7 blocks · 83 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J12](oomp_normalized/presentation/functional_blocks.html#B1) | I²C access | SCL and SDA reach the Pi. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B3) | Serial access | RX and TX reach the Pi. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B4) | SPI and control | CS, MISO, MOSI and SCK reach the Pi. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B5) | Power rails | Shared contacts on 3.3V, 5V, GND. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B6) | Digital I/O | D6, D7, D12, D16, D20 and D21 reach U3. |
| [U3](oomp_normalized/presentation/functional_blocks.html#B7) | Pi peripheral I/O | SCL, SDA, SPI, RX, TX and GPIO reach the shield. ID_SCL and ID_SDA have no peers. |
<!-- catalogue-blocks:end -->
