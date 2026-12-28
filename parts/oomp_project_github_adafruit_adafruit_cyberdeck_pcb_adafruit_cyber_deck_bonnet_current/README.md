# Adafruit CyberDeck Bonnet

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

OOMP matched **6 of 12 eligible references (50.0%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 27 other references. The PCB contains 22 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C34 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| CONN1, CONN3 | 2 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7, R8 | 2 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| D2 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| NEOPIX0 | JST PH 3 | JSTPH3 | No supported OOMP component family could be inferred. |
| RPI1 | RASPBERRYPI_BPLUS_IDC | 2X20 | PCB pad count or mounting type conflicts with the inferred part. |
| RPI2 | RASPBERRYPI_BPLUS_2X20_THMSMT_TOP | RASPI_2X20_THMSMT_TOP | PCB pad count or mounting type conflicts with the inferred part. |
| SENSE0 | JST PH 3 | JSTPH3 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-CYBERDECK-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=669ace) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_cyberdeck_pcb_adafruit_cyber_deck_bonnet_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [passive_adapter](../../navigation/board_pattern/passive_adapter/README.md) / [raspberry_pi](../../navigation/board_pattern/passive_adapter/raspberry_pi/README.md) / [example_0001](../board_pattern_passive_adapter_raspberry_pi/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit Cyber Deck Bonnet modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0413/README.md) · [SPI](../interface_digital_spi/example/example_0184/README.md) · [UART](../interface_digital_uart/example/example_0216/README.md) |
| [Form factor](../form_factor/README.md) | [Raspberry Pi Bonnet](../form_factor_raspberry_pi_bonnet/example/example_0010/README.md) |
| [Connector standard](../connector_standard/README.md) | [Raspberry Pi 40-pin](../connector_standard_expansion_raspberry_pi_40_pin/example/example_0014/README.md) · [STEMMA QT](../connector_standard_i2c_stemma_qt/example/example_0106/README.md) |

[Clamp](#circuit-1) | [I²C · JST SH](#circuit-2) | [Supply select](#circuit-3) | [GPIO header](#circuit-4) | [GPIO header](#circuit-5) | [Power and data · JST PH](#circuit-6) | [VCC rail bypass](#circuit-7)

<a name="circuit-1"></a>
### Clamp · 2 × 3.6V

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Clamp · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=669ace&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [clamp](../../navigation/functional_block/protection/clamp/README.md) / [example_0001](../functional_block_protection_clamp/example/example_0001/README.md) | D1 3.6V (unmatched) · [R7 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B2 · Clamp · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=669ace&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [clamp](../../navigation/functional_block/protection/clamp/README.md) / [example_0002](../functional_block_protection_clamp/example/example_0002/README.md) | D2 3.6V (unmatched) · [R8 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-2"></a>
### I²C · JST SH · CONN1 · 4 pads · 1 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · I²C · JST SH · CONN1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=669ace&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [stemma_qt](../../navigation/functional_block/connector/i2c/stemma_qt/README.md) / [example_0079](../functional_block_connector_i2c_stemma_qt/example/example_0079/README.md)<br>CONN1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [sh](../../navigation/functional_block/connector/i2c/jst/sh/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md)<br>CONN3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [sh](../../navigation/functional_block/connector/i2c/jst/sh/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | [CONN1 STEMMA_I2C_QT](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [CONN3 STEMMA_I2C_QT](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) |

<a name="circuit-3"></a>
### Supply select · SJ1 · SOLDERJUMPER_2WAY

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Supply select · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=669ace&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [supply_select](../../navigation/functional_block/configuration/supply_select/README.md) / [example_0002](../functional_block_configuration_supply_select/example/example_0002/README.md) | SJ1 SOLDERJUMPER_2WAY (unmatched) |

<a name="circuit-4"></a>
### GPIO header · RPI2 · 80 pads

| Circuit and taxonomy | Components |
|---|---|
| [B5 · GPIO header · RPI2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=669ace&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [raspberry_pi](../../navigation/functional_block/connector/header/raspberry_pi/README.md) / [example_0008](../functional_block_connector_header_raspberry_pi/example/example_0008/README.md)<br>RPI2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) | RPI2 RASPBERRYPI_BPLUS_2X20_THMSMT_TOP (unmatched) |

<a name="circuit-5"></a>
### GPIO header · RPI1 · 2 × 20 · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B6 · GPIO header · RPI1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=669ace&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [raspberry_pi](../../navigation/functional_block/connector/header/raspberry_pi/README.md) / [example_0009](../functional_block_connector_header_raspberry_pi/example/example_0009/README.md)<br>RPI1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/gpio/header/2_54_mm/dual_row/README.md) | RPI1 RASPBERRYPI_BPLUS_IDC (unmatched) |

<a name="circuit-6"></a>
### Power and data · JST PH · 2 × 3 pads · 2 mm

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Power and data · JST PH · NEOPIX0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=669ace&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [example_0022](../functional_block_connector_jst/example/example_0022/README.md)<br>NEOPIX0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [jst](../../navigation/functional_block/connector/power_and_data/jst/README.md) / [ph](../../navigation/functional_block/connector/power_and_data/jst/ph/README.md) / [2_mm](../../navigation/functional_block/connector/power_and_data/jst/ph/2_mm/README.md) | NEOPIX0 JST PH 3 (unmatched) |
| [B8 · Power and data · JST PH · SENSE0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=669ace&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [example_0023](../functional_block_connector_jst/example/example_0023/README.md)<br>SENSE0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [jst](../../navigation/functional_block/connector/power_and_data/jst/README.md) / [ph](../../navigation/functional_block/connector/power_and_data/jst/ph/README.md) / [2_mm](../../navigation/functional_block/connector/power_and_data/jst/ph/2_mm/README.md) | SENSE0 JST PH 3 (unmatched) |

<a name="circuit-7"></a>
### VCC rail bypass · 2 × 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B9 · VCC rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=669ace&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0680](../functional_block_power_supply_bypass/example/example_0680/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B10 · VCC rail bypass · C34](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=669ace&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0680](../functional_block_power_supply_bypass/example/example_0680/README.md) | [C34 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

3.3V and 3.3V@1 are distinct in CAD. SJ1 selects VCC for both three-pin ports. QT stays on 3.3V. Small left outline gap.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

10 blocks · 157 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [RPI2](oomp_normalized/presentation/functional_blocks.html#B5) | Pi interface | SPI and UART pass between Pi rows. I²C reaches QT. GPIO18 and GPIO13 feed the two JST branches. |
| [RPI1](oomp_normalized/presentation/functional_blocks.html#B6) | Pi interface | SPI and UART pass between Pi rows. I²C reaches QT. GPIO18 and GPIO13 feed the two JST branches. |
<!-- catalogue-blocks:end -->
