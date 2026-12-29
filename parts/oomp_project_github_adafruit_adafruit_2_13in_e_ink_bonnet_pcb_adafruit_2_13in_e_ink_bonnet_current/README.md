# Adafruit 2.13in eInk Bonnet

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

OOMP matched **21 of 27 eligible references (77.8%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 32 other references. The PCB contains 35 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C15, C21 | 3 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3, C4, C6, C16, C22, C23, C24 | 8 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5 | 1 | [`electronic_capacitor_0805_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0805_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| CONN2 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1, D2, D3 | 3 | [`electronic_diode_schottky_sod_123_onsemi_mbr0540`](https://oom.lt/electronic_diode_schottky_sod_123_onsemi_mbr0540) | Catalogue order code or supplier number, footprint and pad count agree. | awaiting render |
| R2, R3, R5, R6 | 4 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0805_0_47_ohm`](https://oom.lt/electronic_resistor_0805_0_47_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| EINK1 | EINK_24PIN_213IN | EINK_213IN_104X212 | No supported OOMP component family could be inferred. |
| L1 | 10uH | INDUCTOR_4X4MM_NR401 | Component family was inferred, but package size was not. |
| Q5 | IRLML0100 | SOT23-3 | Component family was inferred, but package size was not. |
| RPI2 | RASPBERRYPI_BPLUS_SMT_NODIM | PI_BONNET_SMT_NODIM | PCB pad count or mounting type conflicts with the inferred part. |
| SW3 | SWITCH_PUSHBUTTON_3.5X6MM | TACTILE_3X6MM | No supported OOMP component family could be inferred. |
| SW4 | SWITCH_PUSHBUTTON_3.5X6MM | TACTILE_3X6MM | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-2-13in-eInk-Bonnet-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=480f35) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_2_13in_e_ink_bonnet_pcb_adafruit_2_13in_e_ink_bonnet_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display](../../navigation/board_pattern/display/README.md) / [e_paper](../../navigation/board_pattern/display/e_paper/README.md) / [example_0009](../board_pattern_display_e_paper/example/example_0009/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit 2.13in e Ink Bonnet modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0296/README.md) · [SPI](../interface_digital_spi/example/example_0124/README.md) |
| [Form factor](../form_factor/README.md) | [Raspberry Pi Bonnet](../form_factor_raspberry_pi_bonnet/example/example_0008/README.md) |
| [Connector standard](../connector_standard/README.md) | [Raspberry Pi 40-pin](../connector_standard_expansion_raspberry_pi_40_pin/example/example_0011/README.md) · [STEMMA QT](../connector_standard_i2c_stemma_qt/example/example_0082/README.md) |
| [Component role](../component_role/README.md) | [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0097/README.md) |

[E paper](#circuit-1) | [Display bias](#circuit-2) | [I²C · JST SH](#circuit-3) | [Rail bias](#circuit-4) | [GPIO header](#circuit-5) | [Switch](#circuit-6) | [3.3V rail bypass](#circuit-7) | [Reset bias](#circuit-8)

<a name="circuit-1"></a>
### E paper · EINK1 · EINK_24PIN_213IN

| Circuit and taxonomy | Components |
|---|---|
| [B1 · E paper · EINK1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=480f35&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [e_paper](../../navigation/functional_block/display/e_paper/README.md) / [example_0009](../functional_block_display_e_paper/example/example_0009/README.md) | EINK1 EINK_24PIN_213IN (unmatched) · [C16 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C22 1uF/25V](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C23 1uF/25V](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C24 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C2 1uF/10V](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C6 1uF/10V](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |

<a name="circuit-2"></a>
### Display bias · Q5 · IRLML0100

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Display bias · Q5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=480f35&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [display_bias](../../navigation/functional_block/power_supply/display_bias/README.md) / [example_0006](../functional_block_power_supply_display_bias/example/example_0006/README.md) | Q5 IRLML0100 (unmatched) · L1 10uH (unmatched) · [D1 MBR0540](https://oom.lt/electronic_diode_schottky_sod_123_onsemi_mbr0540) · [D2 MBR0540](https://oom.lt/electronic_diode_schottky_sod_123_onsemi_mbr0540) · [D3 MBR0540](https://oom.lt/electronic_diode_schottky_sod_123_onsemi_mbr0540) · [C3 1uF/25V](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C4 1uF/25V](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C5 4.7uF/25V](https://oom.lt/electronic_capacitor_0805_4_7_micro_farad) · [R4 0.47ohm](https://oom.lt/electronic_resistor_0805_0_47_ohm) |

<a name="circuit-3"></a>
### I²C · JST SH · CONN2 · 4 pads · 1 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · I²C · JST SH · CONN2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=480f35&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [stemma_qt](../../navigation/functional_block/connector/i2c/stemma_qt/README.md) / [example_0063](../functional_block_connector_i2c_stemma_qt/example/example_0063/README.md)<br>CONN2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [sh](../../navigation/functional_block/connector/i2c/jst/sh/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | [CONN2 STEMMA_I2C_QT](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) |

<a name="circuit-4"></a>
### Rail bias · 3 × 100K

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Rail bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=480f35&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0229](../functional_block_analog_rail_bias/example/example_0229/README.md) | [R2 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B5 · Rail bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=480f35&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0230](../functional_block_analog_rail_bias/example/example_0230/README.md) | [R3 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B6 · Rail bias · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=480f35&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0231](../functional_block_analog_rail_bias/example/example_0231/README.md) | [R5 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) |

<a name="circuit-5"></a>
### GPIO header · RPI2 · 2 × 20 · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B7 · GPIO header · RPI2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=480f35&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [host](../../navigation/functional_block/connector/host/README.md) / [raspberry_pi](../../navigation/functional_block/connector/host/raspberry_pi/README.md) / [example_0008](../functional_block_connector_host_raspberry_pi/example/example_0008/README.md)<br>RPI2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/gpio/header/2_54_mm/dual_row/README.md) | RPI2 RASPBERRYPI_BPLUS_SMT_NODIM (unmatched) |

<a name="circuit-6"></a>
### Switch · 2 × SWITCH_PUSHBUTTON_3.5X6MM

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Switch · SW3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=480f35&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0140](../functional_block_input_switch/example/example_0140/README.md) | SW3 SWITCH_PUSHBUTTON_3.5X6MM (unmatched) |
| [B9 · Switch · SW4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=480f35&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0141](../functional_block_input_switch/example/example_0141/README.md) | SW4 SWITCH_PUSHBUTTON_3.5X6MM (unmatched) |

<a name="circuit-7"></a>
### 3.3V rail bypass · 2 × 10uF/10V+ · 10µF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B10 · 3.3V rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=480f35&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0031](../functional_block_power_supply_bypass/example/example_0031/README.md) | [C1 10uF/10V+](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B11 · 3.3V rail bypass · C15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=480f35&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0031](../functional_block_power_supply_bypass/example/example_0031/README.md) | [C15 10uF/10V+](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B12 · 3.3V rail bypass · C21](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=480f35&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0265](../functional_block_power_supply_bypass/example/example_0265/README.md) | [C21 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-8"></a>
### Reset bias · R6 · 100K

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Reset bias · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=480f35&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0022](../functional_block_programming_reset_bias/example/example_0022/README.md) | [R6 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Q5 switches L1 under GDR control. RESE returns via R4. CS is pulled high and BUSY returns to the Pi.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

13 blocks · 118 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [RPI2](oomp_normalized/presentation/functional_blocks.html#B7) | Pi e-paper interface | MOSI and SCLK reach the display with CS, DC, RESET and BUSY. No MISO is assigned. |
<!-- catalogue-blocks:end -->
