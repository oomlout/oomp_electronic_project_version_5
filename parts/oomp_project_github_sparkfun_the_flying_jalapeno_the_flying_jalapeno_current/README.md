# HARDWARE/The Flying Jalapeno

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

OOMP matched **62 of 82 eligible references (75.6%)**. Those matches cover 16 distinct catalogue entries. The matcher excluded 61 other references. The PCB contains 97 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C4, C7, C9, C13, C17, C18, C19, C21, C22 | 11 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5, C6, C10, C11, C14, C15 | 6 | [`electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj`](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| C12 | 1 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C20 | 1 | [`electronic_capacitor_0603_10_nano_farad`](https://oom.lt/electronic_capacitor_0603_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1, D3, D4, D6 | 4 | [`electronic_led_1206_red`](https://oom.lt/electronic_led_1206_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D5 | 1 | [`electronic_diode_schottky_sma_onsemi_mbra140t3g`](https://oom.lt/electronic_diode_schottky_sma_onsemi_mbra140t3g) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| R1, R15, R21 | 3 | [`electronic_resistor_0603_715_ohm`](https://oom.lt/electronic_resistor_0603_715_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R10, R12, R13, R17, R28, R30, R32, R33, R37 | 11 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R16, R19 | 3 | [`electronic_resistor_0603_240_ohm`](https://oom.lt/electronic_resistor_0603_240_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R6, R20, R22, R23, R24, R25, R31 | 8 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7, R8, R18 | 3 | [`electronic_resistor_0603_390_ohm`](https://oom.lt/electronic_resistor_0603_390_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9, R29 | 2 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R11, R14, R34 | 3 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R26, R27 | 2 | [`electronic_resistor_0603_22000000_ohm`](https://oom.lt/electronic_resistor_0603_22000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R35, R36 | 2 | [`electronic_resistor_0603_470_ohm`](https://oom.lt/electronic_resistor_0603_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U5 | 1 | [`electronic_ic_interface_bidirectional_i2c_level_translator_vssop_8_texas_instruments_pca9306dcur`](https://oom.lt/electronic_ic_interface_bidirectional_i2c_level_translator_vssop_8_texas_instruments_pca9306dcur) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C3 | 100uF | NIC_10X10.5_CAP | Component family was inferred, but package size was not. |
| C8 | 100uF | NIC_10X10.5_CAP | Component family was inferred, but package size was not. |
| F1 | PTCTHERMISTOR1206 | PTC-1206 | No supported OOMP component family could be inferred. |
| JP1 | 7V | POWER_JACK_PTH_LOCK | No supported OOMP component family could be inferred. |
| JP2 | FTDI | FTDI_DEVICE_RA_SMT | No supported OOMP component family could be inferred. |
| JP3 | AVR_SPI_PRG_6PTH | 2X3 | No supported OOMP component family could be inferred. |
| JP4 | 2x30 RA FEMALE HEADER | FLYING_JALAPENO_V3_F | Component family was inferred, but package size was not. |
| Q1 | BSS138, 200mA/50V | SOT23-3 | Component family was inferred, but package size was not. |
| Q2 | MMBT2222A | SOT23-3 | Component family was inferred, but package size was not. |
| Q3 | NDP6020P | TO220V | Component family was inferred, but package size was not. |
| Q4 | MMBT2222A | SOT23-3 | Component family was inferred, but package size was not. |
| Q5 | NDP6020P | TO220V | Component family was inferred, but package size was not. |
| Q6 | BSS138, 200mA/50V | SOT23-3 | Component family was inferred, but package size was not. |
| S1 | SWITCH-MOMENTARY-2SMD-REDUNDANT | TACTILE-SWITCH-SMD | No supported OOMP component family could be inferred. |
| U1 | ATMEGA2560AU | TQFP100 | No supported OOMP component family could be inferred. |
| U2 | LM1117 | SOT223 | LM1117 needs evidence for adjustable output and feedback |
| U3 | LM1117 | SOT223 | LM1117 needs evidence for adjustable output and feedback |
| U4 | LM1117 | SOT223 | LM1117 needs evidence for adjustable output and feedback |
| U6 | 3.3V MIC5205 | SOT23-5 | No supported OOMP component family could be inferred. |
| Y1 | 16MHZ | RESONATOR-SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/The_Flying_Jalapeno)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_the_flying_jalapeno_the_flying_jalapeno_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [test](../../navigation/board_pattern/test/README.md) / [fixture](../../navigation/board_pattern/test/fixture/README.md) / [example_0003](../board_pattern_test_fixture/example/example_0003/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="The Flying Jalapeno modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0856/README.md) · [UART](../interface_digital_uart/example/example_0449/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0706/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0785/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0773/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0518/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0681/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0307/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0276/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Load switch](#circuit-1) | [Activity](#circuit-2) | [Indicator](#circuit-3) | [Microcontroller](#circuit-4) | [Linear regulator](#circuit-5) | [Linear regulator](#circuit-6) | [Linear regulator](#circuit-7) | [Linear regulator](#circuit-8) | [Capacitor](#circuit-9) | [Diode](#circuit-10) | [Rail bias](#circuit-11) | [Resistor](#circuit-12) | [Transistor](#circuit-13) | [Crystal](#circuit-14) | [Strap](#circuit-15) | [Contact](#circuit-16) | [GPIO header](#circuit-17) | [ISP header](#circuit-18) | [UART header](#circuit-19) | [Switch](#circuit-20) | [Pca9306](#circuit-21) | [VCC rail bypass](#circuit-22) | [3.3V rail bypass](#circuit-23) | [Reset bias](#circuit-24) | [Overcurrent](#circuit-25)

<a name="circuit-1"></a>
### Load switch · 2 × NDP6020P

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Load switch · Q3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [load_switch](../../navigation/functional_block/power_supply/load_switch/README.md) / [example_0024](../functional_block_power_supply_load_switch/example/example_0024/README.md) | Q3 NDP6020P (unmatched) · Q2 MMBT2222A (unmatched) |
| [B2 · Load switch · Q5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [load_switch](../../navigation/functional_block/power_supply/load_switch/README.md) / [example_0025](../functional_block_power_supply_load_switch/example/example_0025/README.md) | Q5 NDP6020P (unmatched) · Q4 MMBT2222A (unmatched) |

<a name="circuit-2"></a>
### Activity · 3 × RED

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Activity · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0890](../functional_block_indicator_activity/example/example_0890/README.md) | [D1 RED](https://oom.lt/electronic_led_1206_red) · [R5 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B4 · Activity · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0891](../functional_block_indicator_activity/example/example_0891/README.md) | [D3 RED](https://oom.lt/electronic_led_1206_red) · [R6 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B5 · Activity · D4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0892](../functional_block_indicator_activity/example/example_0892/README.md) | [D4 RED](https://oom.lt/electronic_led_1206_red) · [R20 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-3"></a>
### Indicator · D6 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Indicator · D6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0334](../functional_block_indicator_status_power/example/example_0334/README.md) | [D6 RED](https://oom.lt/electronic_led_1206_red) · [R31 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-4"></a>
### Microcontroller · U1 · ATMEGA2560AU

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Microcontroller · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega2560](../../navigation/functional_block/controller/microcontroller/atmega2560/README.md) / [example_0002](../functional_block_controller_microcontroller_atmega2560/example/example_0002/README.md)<br>↳ Local bypass · C22 0.1uF · VCC to GND (inferred, 2.45 mm) | U1 ATMEGA2560AU (unmatched) |
| [B74 · Local bypass for U1 (inferred) · C22](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B74)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1238](../functional_block_power_supply_bypass/example/example_1238/README.md) | [C22 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-5"></a>
### Linear regulator · U2 · LM1117

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [example_0110](../functional_block_power_supply_linear_regulator/example/example_0110/README.md) | [U2 LM1117](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_adjustable_sot_223_3_texas_instruments_lm1117impx_adj_nopb) (candidate) |

<a name="circuit-6"></a>
### Linear regulator · U3 · LM1117

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Linear regulator · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [example_0112](../functional_block_power_supply_linear_regulator/example/example_0112/README.md) | [U3 LM1117](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_adjustable_sot_223_3_texas_instruments_lm1117impx_adj_nopb) (candidate) |

<a name="circuit-7"></a>
### Linear regulator · U4 · LM1117

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Linear regulator · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [example_0111](../functional_block_power_supply_linear_regulator/example/example_0111/README.md) | [U4 LM1117](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_adjustable_sot_223_3_texas_instruments_lm1117impx_adj_nopb) (candidate) |

<a name="circuit-8"></a>
### Linear regulator · U6 · 3.3V MIC5205

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Linear regulator · U6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5205](../../navigation/functional_block/power_supply/linear_regulator/mic5205/README.md) / [example_0017](../functional_block_power_supply_linear_regulator_mic5205/example/example_0017/README.md)<br>↳ Output bypass · C12 10uF · 3.3V to GND | U6 3.3V MIC5205 (unmatched) · [C12 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |

<a name="circuit-9"></a>
### Capacitor · 6 × 0.1uF · 5 × 10uF + 2 more

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Capacitor · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1642](../functional_block_analog_capacitor/example/example_1642/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B13 · Capacitor · C13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1643](../functional_block_analog_capacitor/example/example_1643/README.md) | [C13 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B14 · Capacitor · C17](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1644](../functional_block_analog_capacitor/example/example_1644/README.md) | [C17 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B15 · Capacitor · C18](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1645](../functional_block_analog_capacitor/example/example_1645/README.md) | [C18 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B16 · Capacitor · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1646](../functional_block_analog_capacitor/example/example_1646/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B17 · Capacitor · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1647](../functional_block_analog_capacitor/example/example_1647/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B18 · Capacitor · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1648](../functional_block_analog_capacitor/example/example_1648/README.md) | C3 100uF (unmatched) |
| [B19 · Capacitor · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1649](../functional_block_analog_capacitor/example/example_1649/README.md) | C8 100uF (unmatched) |
| [B20 · Capacitor · C20](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1650](../functional_block_analog_capacitor/example/example_1650/README.md) | [C20 10nF](https://oom.lt/electronic_capacitor_0603_10_nano_farad) |
| [B21 · Capacitor · C11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1651](../functional_block_analog_capacitor/example/example_1651/README.md) | [C11 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj) |
| [B22 · Capacitor · C14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1652](../functional_block_analog_capacitor/example/example_1652/README.md) | [C14 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj) |
| [B23 · Capacitor · C15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1651](../functional_block_analog_capacitor/example/example_1651/README.md) | [C15 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj) |
| [B24 · Capacitor · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1653](../functional_block_analog_capacitor/example/example_1653/README.md) | [C5 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj) |
| [B25 · Capacitor · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1651](../functional_block_analog_capacitor/example/example_1651/README.md) | [C6 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj) |

<a name="circuit-10"></a>
### Diode · D5 · MBRA140

| Circuit and taxonomy | Components |
|---|---|
| [B26 · Diode · D5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0580](../functional_block_analog_diode/example/example_0580/README.md) | [D5 MBRA140](https://oom.lt/electronic_diode_schottky_sma_onsemi_mbra140t3g) |

<a name="circuit-11"></a>
### Rail bias · 2 × 100k · 2 × 10K + 3 more

| Circuit and taxonomy | Components |
|---|---|
| [B27 · Rail bias · R29](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1910](../functional_block_analog_rail_bias/example/example_1910/README.md) | [R29 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B28 · Rail bias · R9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1911](../functional_block_analog_rail_bias/example/example_1911/README.md) | [R9 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B29 · Rail bias · R17](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1912](../functional_block_analog_rail_bias/example/example_1912/README.md) | [R17 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B30 · Rail bias · R33](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1913](../functional_block_analog_rail_bias/example/example_1913/README.md) | [R33 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B31 · Rail bias · R16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1914](../functional_block_analog_rail_bias/example/example_1914/README.md) | [R16 240](https://oom.lt/electronic_resistor_0603_240_ohm) |
| [B32 · Rail bias · R18](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1915](../functional_block_analog_rail_bias/example/example_1915/README.md) | [R18 390](https://oom.lt/electronic_resistor_0603_390_ohm) |
| [B33 · Rail bias · R15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1916](../functional_block_analog_rail_bias/example/example_1916/README.md) | [R15 715](https://oom.lt/electronic_resistor_0603_715_ohm) |

<a name="circuit-12"></a>
### Resistor · 8 × 10K · 4 × 1k + 6 more

| Circuit and taxonomy | Components |
|---|---|
| [B34 · Resistor · R11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1222](../functional_block_analog_resistor/example/example_1222/README.md) | [R11 100](https://oom.lt/electronic_resistor_0603_100_ohm) |
| [B35 · Resistor · R14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1223](../functional_block_analog_resistor/example/example_1223/README.md) | [R14 100](https://oom.lt/electronic_resistor_0603_100_ohm) |
| [B36 · Resistor · R34](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1224](../functional_block_analog_resistor/example/example_1224/README.md) | [R34 100](https://oom.lt/electronic_resistor_0603_100_ohm) |
| [B37 · Resistor · R10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1225](../functional_block_analog_resistor/example/example_1225/README.md) | [R10 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B38 · Resistor · R12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1226](../functional_block_analog_resistor/example/example_1226/README.md) | [R12 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B39 · Resistor · R13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1227](../functional_block_analog_resistor/example/example_1227/README.md) | [R13 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B40 · Resistor · R28](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1228](../functional_block_analog_resistor/example/example_1228/README.md) | [R28 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B41 · Resistor · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B41)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1229](../functional_block_analog_resistor/example/example_1229/README.md) | [R3 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B42 · Resistor · R30](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B42)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1230](../functional_block_analog_resistor/example/example_1230/README.md) | [R30 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B43 · Resistor · R32](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B43)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1231](../functional_block_analog_resistor/example/example_1231/README.md) | [R32 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B44 · Resistor · R37](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B44)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1232](../functional_block_analog_resistor/example/example_1232/README.md) | [R37 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B45 · Resistor · R22](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B45)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1233](../functional_block_analog_resistor/example/example_1233/README.md) | [R22 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B46 · Resistor · R23](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B46)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1234](../functional_block_analog_resistor/example/example_1234/README.md) | [R23 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B47 · Resistor · R24](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B47)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1235](../functional_block_analog_resistor/example/example_1235/README.md) | [R24 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B48 · Resistor · R25](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B48)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1236](../functional_block_analog_resistor/example/example_1236/README.md) | [R25 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B49 · Resistor · R26](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B49)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1237](../functional_block_analog_resistor/example/example_1237/README.md) | [R26 22M](https://oom.lt/electronic_resistor_0603_22000000_ohm) |
| [B50 · Resistor · R27](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B50)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1238](../functional_block_analog_resistor/example/example_1238/README.md) | [R27 22M](https://oom.lt/electronic_resistor_0603_22000000_ohm) |
| [B51 · Resistor · R19](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B51)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1239](../functional_block_analog_resistor/example/example_1239/README.md) | [R19 240](https://oom.lt/electronic_resistor_0603_240_ohm) |
| [B52 · Resistor · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B52)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1240](../functional_block_analog_resistor/example/example_1240/README.md) | [R4 240](https://oom.lt/electronic_resistor_0603_240_ohm) |
| [B53 · Resistor · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B53)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1241](../functional_block_analog_resistor/example/example_1241/README.md) | [R7 390](https://oom.lt/electronic_resistor_0603_390_ohm) |
| [B54 · Resistor · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B54)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1242](../functional_block_analog_resistor/example/example_1242/README.md) | [R8 390](https://oom.lt/electronic_resistor_0603_390_ohm) |
| [B55 · Resistor · R35](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B55)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1243](../functional_block_analog_resistor/example/example_1243/README.md) | [R35 470](https://oom.lt/electronic_resistor_0603_470_ohm) |
| [B56 · Resistor · R36](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B56)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1244](../functional_block_analog_resistor/example/example_1244/README.md) | [R36 470](https://oom.lt/electronic_resistor_0603_470_ohm) |
| [B57 · Resistor · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B57)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1245](../functional_block_analog_resistor/example/example_1245/README.md) | [R1 715](https://oom.lt/electronic_resistor_0603_715_ohm) |
| [B58 · Resistor · R21](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B58)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1246](../functional_block_analog_resistor/example/example_1246/README.md) | [R21 715](https://oom.lt/electronic_resistor_0603_715_ohm) |

<a name="circuit-13"></a>
### Transistor · 2 × BSS138, 200mA/50V

| Circuit and taxonomy | Components |
|---|---|
| [B59 · Transistor · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B59)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [example_0312](../functional_block_analog_transistor/example/example_0312/README.md) | Q1 BSS138, 200mA/50V (unmatched) |
| [B60 · Transistor · Q6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B60)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [example_0313](../functional_block_analog_transistor/example/example_0313/README.md) | Q6 BSS138, 200mA/50V (unmatched) |

<a name="circuit-14"></a>
### Crystal · Y1 · 16MHZ

| Circuit and taxonomy | Components |
|---|---|
| [B61 · Crystal · Y1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B61)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0181](../functional_block_clock_crystal/example/example_0181/README.md) | Y1 16MHZ (unmatched) |

<a name="circuit-15"></a>
### Strap · 3 × JUMPER-PAD-3-2OF3_NC_BY_PASTE · PTC Bypass

| Circuit and taxonomy | Components |
|---|---|
| [B62 · Strap · SJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B62)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_1002](../functional_block_configuration_strap/example/example_1002/README.md) | SJ2 JUMPER-PAD-3-2OF3_NC_BY_PASTE (unmatched) |
| [B63 · Strap · SJ3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B63)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_1003](../functional_block_configuration_strap/example/example_1003/README.md) | SJ3 JUMPER-PAD-3-2OF3_NC_BY_PASTE (unmatched) |
| [B64 · Strap · SJ4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B64)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_1004](../functional_block_configuration_strap/example/example_1004/README.md) | SJ4 JUMPER-PAD-3-2OF3_NC_BY_PASTE (unmatched) |
| [B65 · Strap · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B65)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_1005](../functional_block_configuration_strap/example/example_1005/README.md) | SJ1 PTC Bypass (unmatched) |

<a name="circuit-16"></a>
### Contact · JP1 · 7V

| Circuit and taxonomy | Components |
|---|---|
| [B66 · Contact · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B66)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0424](../functional_block_connector_contact/example/example_0424/README.md) | JP1 7V (unmatched) |

<a name="circuit-17"></a>
### GPIO header · JP4 · 2 × 30 · 2 mm

| Circuit and taxonomy | Components |
|---|---|
| [B67 · GPIO header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B67)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2758](../functional_block_connector_header/example/example_2758/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_mm](../../navigation/functional_block/connector/gpio/header/2_mm/README.md) / [dual_row](../../navigation/functional_block/connector/gpio/header/2_mm/dual_row/README.md) | JP4 2x30 RA FEMALE HEADER (unmatched) |

<a name="circuit-18"></a>
### ISP header · JP3 · 2 × 3 · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B68 · ISP header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B68)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [isp](../../navigation/functional_block/connector/header/isp/README.md) / [example_0012](../functional_block_connector_header_isp/example/example_0012/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [isp](../../navigation/functional_block/connector/isp/README.md) / [header](../../navigation/functional_block/connector/isp/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/isp/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/isp/header/2_54_mm/dual_row/README.md) | JP3 AVR_SPI_PRG_6PTH (unmatched) |

<a name="circuit-19"></a>
### UART header · JP2 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B69 · UART header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B69)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [uart](../../navigation/functional_block/connector/header/uart/README.md) / [example_0008](../functional_block_connector_header_uart/example/example_0008/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | JP2 FTDI (unmatched) |

<a name="circuit-20"></a>
### Switch · S1 · SWITCH-MOMENTARY-2SMD-REDUNDANT

| Circuit and taxonomy | Components |
|---|---|
| [B70 · Switch · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B70)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0692](../functional_block_input_switch/example/example_0692/README.md) | S1 SWITCH-MOMENTARY-2SMD-REDUNDANT (unmatched) |

<a name="circuit-21"></a>
### Pca9306 · U5 · PCA9306

| Circuit and taxonomy | Components |
|---|---|
| [B71 · Pca9306 · U5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B71)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [pca9306](../../navigation/functional_block/level_translation/integrated/pca9306/README.md) / [example_0008](../functional_block_level_translation_integrated_pca9306/example/example_0008/README.md) | [U5 PCA9306](https://oom.lt/electronic_ic_interface_bidirectional_i2c_level_translator_vssop_8_texas_instruments_pca9306dcur) |

<a name="circuit-22"></a>
### VCC rail bypass · 3 × 0.1uF · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B72 · VCC rail bypass · C19](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B72)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1238](../functional_block_power_supply_bypass/example/example_1238/README.md) | [C19 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B73 · VCC rail bypass · C21](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B73)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1238](../functional_block_power_supply_bypass/example/example_1238/README.md) | [C21 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B76 · VCC rail bypass · C9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B76)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0982](../functional_block_power_supply_bypass/example/example_0982/README.md) | [C9 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B77 · VCC rail bypass · C10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B77)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1248](../functional_block_power_supply_bypass/example/example_1248/README.md) | [C10 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj) |

<a name="circuit-23"></a>
### 3.3V rail bypass · C7 · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B75 · 3.3V rail bypass · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B75)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1169](../functional_block_power_supply_bypass/example/example_1169/README.md) | [C7 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-24"></a>
### Reset bias · R2 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B78 · Reset bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B78)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0140](../functional_block_programming_reset_bias/example/example_0140/README.md) | [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-25"></a>
### Overcurrent · F1 · PTCTHERMISTOR1206

| Circuit and taxonomy | Components |
|---|---|
| [B79 · Overcurrent · F1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8718e&block=B79)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [example_0075](../functional_block_protection_overcurrent/example/example_0075/README.md) | F1 PTCTHERMISTOR1206 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U5 translates SCL1 and SDA1. Q2 and Q4 control the V1 and V2 high-side switches. Check rail settings before attaching the fixture.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

79 blocks · 364 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP4](oomp_normalized/presentation/functional_blocks.html#B67) | Fixture I/O | SCL1 and SDA1 reach U5. PB1 to PB3 share JP3. Three UART pairs, A0 to A12 and V1/V2 reach the fixture. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B68) | AVR programming | PB1, PB2, PB3 and RESET reach U1. The serial programming pins also reach JP4. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B69) | FTDI serial | Q1 and Q6 couple the serial pair. Check DTR and FTDI_VCC. |
<!-- catalogue-blocks:end -->
