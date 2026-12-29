# Adafruit PiCowbell Adalogger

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

OOMP matched **10 of 15 eligible references (66.7%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 84 other references. The PCB contains 78 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| CONN1 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| IC1 | 1 | [`electronic_ic_clock_management_real_time_clock_calendar_soic_8_nxp_pcf8523t_1_118`](https://oom.lt/electronic_ic_clock_management_real_time_clock_calendar_soic_8_nxp_pcf8523t_1_118) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| JP3, JP4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_15_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_15_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R4 | 3 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| B1 | CR1220 | CR1220-2 | No supported OOMP component family could be inferred. |
| CB1 | PICOWBELL_THM | PICOWBELL_THM | Component family was inferred, but package size was not. |
| Q1 | 32.768 | XTAL3215 | Component family was inferred, but package size was not. |
| SW2 | tact | BTN_RKB2_4.6X2.8 | No supported OOMP component family could be inferred. |
| X1 | MICROSD | MOLEX_104031-0811 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-PiCowbell-Adalogger-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45a2c8) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_pi_cowbell_adalogger_pcb_adafruit_pi_cowbell_adalogger_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [data_logger](../../navigation/board_pattern/data_logger/README.md) / [example_0003](../board_pattern_data_logger/example/example_0003/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit Pi Cowbell Adalogger modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0287/README.md) · [SPI](../interface_digital_spi/example/example_0120/README.md) |
| [Connector standard](../connector_standard/README.md) | [STEMMA QT](../connector_standard_i2c_stemma_qt/example/example_0080/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0128/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0255/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0091/README.md) |

[Realtime](#circuit-1) | [I²C · JST SH](#circuit-2) | [Pullups · I²C](#circuit-3) | [Rail bias](#circuit-4) | [Coin cell](#circuit-5) | [Strap](#circuit-6) | [GPIO header](#circuit-7) | [Pico](#circuit-8) | [Switch](#circuit-9) | [Removable](#circuit-10) | [3.3V rail bypass](#circuit-11)

<a name="circuit-1"></a>
### Realtime · IC1 · RTC_PCF8523/T

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Realtime · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45a2c8&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [realtime](../../navigation/functional_block/clock/realtime/README.md) / [pcf8523](../../navigation/functional_block/clock/realtime/pcf8523/README.md) / [example_0003](../functional_block_clock_realtime_pcf8523/example/example_0003/README.md)<br>↳ Local bypass · C1 10uF · Net-(IC1-VDD) to GND | [IC1 RTC_PCF8523/T](https://oom.lt/electronic_ic_clock_management_real_time_clock_calendar_soic_8_nxp_pcf8523t_1_118) · Q1 32.768 (unmatched) · [R3 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-2"></a>
### I²C · JST SH · CONN1 · 4 pads · 1 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · I²C · JST SH · CONN1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45a2c8&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [stemma_qt](../../navigation/functional_block/connector/i2c/stemma_qt/README.md) / [example_0062](../functional_block_connector_i2c_stemma_qt/example/example_0062/README.md)<br>CONN1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [sh](../../navigation/functional_block/connector/i2c/jst/sh/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [CONN1 STEMMA_I2C_QT](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [JP3 HEADER-1X15](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_15_pin) |

<a name="circuit-3"></a>
### Pullups · I²C · R1 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Pullups · I²C · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45a2c8&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0023](../functional_block_communication_i2c_pullups/example/example_0023/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-4"></a>
### Rail bias · R4 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Rail bias · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45a2c8&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0226](../functional_block_analog_rail_bias/example/example_0226/README.md) | [R4 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-5"></a>
### Coin cell · B1 · CR1220

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Coin cell · B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45a2c8&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [coin_cell](../../navigation/functional_block/battery/coin_cell/README.md) / [example_0006](../functional_block_battery_coin_cell/example/example_0006/README.md) | B1 CR1220 (unmatched) |

<a name="circuit-6"></a>
### Strap · SJ1 · SOLDERJUMPER

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Strap · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45a2c8&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0352](../functional_block_configuration_strap/example/example_0352/README.md) | SJ1 SOLDERJUMPER (unmatched) |

<a name="circuit-7"></a>
### GPIO header · JP4 · 15 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B7 · GPIO header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45a2c8&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0393](../functional_block_connector_header/example/example_0393/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP4 HEADER-1X15](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_15_pin) |

<a name="circuit-8"></a>
### Pico · CB1 · PICOWBELL_THM

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Pico · CB1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45a2c8&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [pico](../../navigation/functional_block/connector/pico/README.md) / [example_0003](../functional_block_connector_pico/example/example_0003/README.md) | CB1 PICOWBELL_THM (unmatched) |

<a name="circuit-9"></a>
### Switch · SW2 · tact

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Switch · SW2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45a2c8&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0364](../functional_block_input_switch/example/example_0364/README.md) | SW2 tact (unmatched) |

<a name="circuit-10"></a>
### Removable · X1 · MICROSD

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Removable · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45a2c8&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [example_0047](../functional_block_memory_removable/example/example_0047/README.md) | X1 MICROSD (unmatched) |

<a name="circuit-11"></a>
### 3.3V rail bypass · C2 · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B11 · 3.3V rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45a2c8&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0671](../functional_block_power_supply_bypass/example/example_0671/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

X1 uses GPIO17 for CARD_CS and SJ1 can link detect to GPIO15. IC1 uses a separate I2C bus and Q1 crystal.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

11 blocks · 120 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
