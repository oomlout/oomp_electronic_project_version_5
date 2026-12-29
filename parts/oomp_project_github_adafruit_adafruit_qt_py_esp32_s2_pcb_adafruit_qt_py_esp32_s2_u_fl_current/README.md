# Adafruit QT Py ESP32-S2 uFL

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

OOMP matched **30 of 41 eligible references (73.2%)**. Those matches cover 13 distinct catalogue entries. The matcher excluded 58 other references. The PCB contains 50 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C6, C8 | 3 | [`electronic_capacitor_0805_22_micro_farad`](https://oom.lt/electronic_capacitor_0805_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3, C5, C13, C15, C19, C20 | 7 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C10, C11, C12, C14 | 5 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C16 | 1 | [`electronic_capacitor_0402_100_pico_farad`](https://oom.lt/electronic_capacitor_0402_100_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C17, C18 | 2 | [`electronic_capacitor_0402_16_pico_farad`](https://oom.lt/electronic_capacitor_0402_16_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q1, Q2 | 2 | [`electronic_switch_tactile_surface_mount_ck_kmr221nglfs`](https://oom.lt/electronic_switch_tactile_surface_mount_ck_kmr221nglfs) | KMR2 contact map consistent, probable geometry. Representative family only. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0402_0_ohm`](https://oom.lt/electronic_resistor_0402_0_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R6 | 2 | [`electronic_resistor_0402_5100_ohm`](https://oom.lt/electronic_resistor_0402_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R17 | 1 | [`electronic_resistor_0402_1000000_ohm`](https://oom.lt/electronic_resistor_0402_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U1 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$11 | 1 | [`electronic_connector_u_fl_surface_mount_i_pex_u_fl_r_smt_1`](https://oom.lt/electronic_connector_u_fl_surface_mount_i_pex_u_fl_r_smt_1) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C7 | TBD | _0402NO | The component value could not be normalized into an OOMP ID. |
| C9 | TBD | _0402NO | The component value could not be normalized into an OOMP ID. |
| CONN1 | STEMMA_I2C_QTSKINNY | JST_SH4_SKINNY | Component family was inferred, but package size was not. |
| D1 | NSR0320 | SOD-323_MINI | different land dimensions; verify mirrored pin numbering |
| D2 | NSR0320 | SOD-323_MINI | different land dimensions; verify mirrored pin numbering |
| L1 | 2nH | _0402 | The exact normalized component is not present in the OOMP parts directory. |
| L2 | 0 ohm | _0402 | No supported OOMP component family could be inferred. |
| LED1 | WS2812B_SK6805_1515 | SK6805_1515 | Component family was inferred, but package size was not. |
| U$15 | ESP32-S2QFN54 | QFN40P700X700X90-57T400N | No supported OOMP component family could be inferred. |
| X6 | USB TYPE C | USB_C_CUSB31-CFM2AX-01-X | Confirm the C165948 supplier code and shield contacts. |
| Y1 | 40MHz | CRYSTAL_2X1.6 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-QT-Py-ESP32-S2-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_qt_py_esp32_s2_pcb_adafruit_qt_py_esp32_s2_u_fl_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu](../../navigation/board_pattern/mcu/README.md) / [esp32](../../navigation/board_pattern/mcu/esp32/README.md) / [example_0005](../board_pattern_mcu_esp32/example/example_0005/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit QT Py ESP32 S2 u FL modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0092/README.md) · [SPI](../interface_digital_spi/example/example_0032/README.md) · [UART](../interface_digital_uart/example/example_0041/README.md) · [USB data](../interface_digital_usb/example/example_0032/README.md) |
| [Connector standard](../connector_standard/README.md) | [STEMMA QT](../connector_standard_i2c_stemma_qt/example/example_0027/README.md) |
| [Component role](../component_role/README.md) | [USB-C CC termination resistor](../component_role_connector_usb_cc_termination_resistor/example/example_0011/README.md) · [USB receptacle](../component_role_connector_usb_receptacle/example/example_0026/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0046/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0050/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0064/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0023/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0022/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[I²C · JST SH](#circuit-1) | [Microcontroller](#circuit-2) | [Linear regulator](#circuit-3) | [Capacitor](#circuit-4) | [Diode](#circuit-5) | [Rail bias](#circuit-6) | [Resistor](#circuit-7) | [Crystal](#circuit-8) | [Load capacitor](#circuit-9) | [Antenna](#circuit-10) | [Data only header](#circuit-11) | [Power and data header](#circuit-12) | [USB](#circuit-13) | [Status](#circuit-14) | [Switch](#circuit-15) | [3.3V rail bypass](#circuit-16) | [Inductor](#circuit-17) | [Reset](#circuit-18) | [Reset bias](#circuit-19) | [Matching capacitor](#circuit-20) | [Matching link](#circuit-21) | [Test contacts](#circuit-22)

<a name="circuit-1"></a>
### I²C · JST SH · CONN1 · 4 pads · 1 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · I²C · JST SH · CONN1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [stemma_qt](../../navigation/functional_block/connector/i2c/stemma_qt/README.md) / [example_0084](../functional_block_connector_i2c_stemma_qt/example/example_0084/README.md)<br>CONN1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [sh](../../navigation/functional_block/connector/i2c/jst/sh/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN1 STEMMA_I2C_QTSKINNY (unmatched) |

<a name="circuit-2"></a>
### Microcontroller · U$15 · ESP32-S2QFN54

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Microcontroller · U$15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [esp32](../../navigation/functional_block/controller/microcontroller/esp32/README.md) / [example_0013](../functional_block_controller_microcontroller_esp32/example/example_0013/README.md) | U$15 ESP32-S2QFN54 (unmatched) · [C8 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) |

<a name="circuit-3"></a>
### Linear regulator · U1 · AP2112K-3.3

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Linear regulator · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) / [example_0052](../functional_block_power_supply_linear_regulator_ap2112k/example/example_0052/README.md)<br>↳ Input bypass · C1 22uF · +5V to GND<br>↳ Output bypass · C6 22uF · 3.3V to GND (inferred, 1.64 mm) | [U1 AP2112K-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) · [C1 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) |
| [B34 · Local bypass for U1 (inferred) · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0673](../functional_block_power_supply_bypass/example/example_0673/README.md) | [C6 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) |

<a name="circuit-4"></a>
### Capacitor · 2 × 1uF · 16pF + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Capacitor · C18](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0432](../functional_block_analog_capacitor/example/example_0432/README.md) | [C18 16pF](https://oom.lt/electronic_capacitor_0402_16_pico_farad) |
| [B5 · Capacitor · C20](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0203](../functional_block_analog_capacitor/example/example_0203/README.md) | [C20 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B6 · Capacitor · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0433](../functional_block_analog_capacitor/example/example_0433/README.md) | [C3 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B7 · Capacitor · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0204](../functional_block_analog_capacitor/example/example_0204/README.md) | C7 TBD (unmatched) |

<a name="circuit-5"></a>
### Diode · 2 ×   NSR0320

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Diode · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0053](../functional_block_analog_diode/example/example_0053/README.md) | [D1   NSR0320](https://oom.lt/electronic_diode_schottky_sod_323_onsemi_nsr0320mw2t1g) (candidate) |
| [B9 · Diode · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0100](../functional_block_analog_diode/example/example_0100/README.md) | [D2   NSR0320](https://oom.lt/electronic_diode_schottky_sod_323_onsemi_nsr0320mw2t1g) (candidate) |

<a name="circuit-6"></a>
### Rail bias · 2 × 5.1K · 10K + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Rail bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0292](../functional_block_analog_rail_bias/example/example_0292/README.md) | [R2 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B11 · Rail bias · R17](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0293](../functional_block_analog_rail_bias/example/example_0293/README.md) | [R17 1Meg](https://oom.lt/electronic_resistor_0402_1000000_ohm) |
| [B12 · Rail bias · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0244](../functional_block_analog_rail_bias/example/example_0244/README.md) | [R5 5.1K](https://oom.lt/electronic_resistor_0402_5100_ohm) |
| [B13 · Rail bias · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0245](../functional_block_analog_rail_bias/example/example_0245/README.md) | [R6 5.1K](https://oom.lt/electronic_resistor_0402_5100_ohm) |

<a name="circuit-7"></a>
### Resistor · R3 · 0

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Resistor · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0168](../functional_block_analog_resistor/example/example_0168/README.md) | [R3 0](https://oom.lt/electronic_resistor_0402_0_ohm) |

<a name="circuit-8"></a>
### Crystal · Y1 · 40MHz

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Crystal · Y1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0028](../functional_block_clock_crystal/example/example_0028/README.md) | Y1 40MHz (unmatched) |

<a name="circuit-9"></a>
### Load capacitor · C17 · 16pF

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Load capacitor · C17](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [load_capacitor](../../navigation/functional_block/clock/load_capacitor/README.md) / [example_0010](../functional_block_clock_load_capacitor/example/example_0010/README.md) | [C17 16pF](https://oom.lt/electronic_capacitor_0402_16_pico_farad) |

<a name="circuit-10"></a>
### Antenna · U$11 · U.FL

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Antenna · U$11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [antenna](../../navigation/functional_block/connector/antenna/README.md) / [example_0001](../functional_block_connector_antenna/example/example_0001/README.md) | [U$11 U.FL](https://oom.lt/electronic_connector_u_fl_surface_mount_i_pex_u_fl_r_smt_1) |

<a name="circuit-11"></a>
### Data only header · JP1 · 7 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Data only header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [qt_py](../../navigation/functional_block/connector/header/qt_py/README.md) / [example_0001](../functional_block_connector_header_qt_py/example/example_0001/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP1 HEADER-1X7_CASTEL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |

<a name="circuit-12"></a>
### Power and data header · JP3 · 7 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Power and data header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [qt_py](../../navigation/functional_block/connector/header/qt_py/README.md) / [example_0002](../functional_block_connector_header_qt_py/example/example_0002/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP3 HEADER-1X7_CASTEL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |

<a name="circuit-13"></a>
### USB · X6 · USB TYPE C

| Circuit and taxonomy | Components |
|---|---|
| [B20 · USB · X6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0133](../functional_block_connector_usb/example/example_0133/README.md) | [X6 USB TYPE C](https://oom.lt/electronic_connector_usb_c_surface_mount_16_pin_korean_hroparts_elec_typec31m12) (candidate) |

<a name="circuit-14"></a>
### Status · LED1 · WS2812B_SK6805_1515

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Status · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0140](../functional_block_indicator_status/example/example_0140/README.md) | LED1 WS2812B_SK6805_1515 (unmatched) |

<a name="circuit-15"></a>
### Switch · Q1 · BOOT0

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Switch · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0166](../functional_block_input_switch/example/example_0166/README.md) | [Q1 BOOT0](https://oom.lt/electronic_switch_tactile_surface_mount_ck_kmr221nglfs) |

<a name="circuit-16"></a>
### 3.3V rail bypass · 5 × 0.1uF · 5 × 1uF + 1 more

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B23 · 3.3V rail bypass · C10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0674](../functional_block_power_supply_bypass/example/example_0674/README.md) | [C10 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B24 · 3.3V rail bypass · C11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0674](../functional_block_power_supply_bypass/example/example_0674/README.md) | [C11 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B25 · 3.3V rail bypass · C12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0674](../functional_block_power_supply_bypass/example/example_0674/README.md) | [C12 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B26 · 3.3V rail bypass · C14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0674](../functional_block_power_supply_bypass/example/example_0674/README.md) | [C14 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B27 · 3.3V rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0674](../functional_block_power_supply_bypass/example/example_0674/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B28 · 3.3V rail bypass · C16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0433](../functional_block_power_supply_bypass/example/example_0433/README.md) | [C16 100pF](https://oom.lt/electronic_capacitor_0402_100_pico_farad) |
| [B29 · 3.3V rail bypass · C13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0104](../functional_block_power_supply_bypass/example/example_0104/README.md) | [C13 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B30 · 3.3V rail bypass · C15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0104](../functional_block_power_supply_bypass/example/example_0104/README.md) | [C15 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B31 · 3.3V rail bypass · C19](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0104](../functional_block_power_supply_bypass/example/example_0104/README.md) | [C19 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B32 · 3.3V rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0104](../functional_block_power_supply_bypass/example/example_0104/README.md) | [C2 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B33 · 3.3V rail bypass · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0104](../functional_block_power_supply_bypass/example/example_0104/README.md) | [C5 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |

<a name="circuit-17"></a>
### Inductor · L1 · 2nH

| Circuit and taxonomy | Components |
|---|---|
| [B35 · Inductor · L1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [inductor](../../navigation/functional_block/power_supply/inductor/README.md) / [example_0019](../functional_block_power_supply_inductor/example/example_0019/README.md) | L1 2nH (unmatched) |

<a name="circuit-18"></a>
### Reset · Q2 · reset

| Circuit and taxonomy | Components |
|---|---|
| [B36 · Reset · Q2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0054](../functional_block_programming_reset/example/example_0054/README.md) | [Q2 reset](https://oom.lt/electronic_switch_tactile_surface_mount_ck_kmr221nglfs) |

<a name="circuit-19"></a>
### Reset bias · R1 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B37 · Reset bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0025](../functional_block_programming_reset_bias/example/example_0025/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |

<a name="circuit-20"></a>
### Matching capacitor · C9 · TBD

| Circuit and taxonomy | Components |
|---|---|
| [B38 · Matching capacitor · C9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [rf](../../navigation/functional_block/rf/README.md) / [matching_capacitor](../../navigation/functional_block/rf/matching_capacitor/README.md) / [example_0001](../functional_block_rf_matching_capacitor/example/example_0001/README.md) | C9 TBD (unmatched) |

<a name="circuit-21"></a>
### Matching link · L2 · 0 ohm

| Circuit and taxonomy | Components |
|---|---|
| [B39 · Matching link · L2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [rf](../../navigation/functional_block/rf/README.md) / [matching_link](../../navigation/functional_block/rf/matching_link/README.md) / [example_0001](../functional_block_rf_matching_link/example/example_0001/README.md) | L2 0 ohm (unmatched) |

<a name="circuit-22"></a>
### Test contacts · 2 × TESTPOINT_1X3 · 2 × TPB1,27

| Circuit and taxonomy | Components |
|---|---|
| [B40 · Test contacts · GND0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0011](../functional_block_test_contact/example/example_0011/README.md) | GND0 TESTPOINT_1X3 (unmatched) |
| [B41 · Test contacts · VBAT0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B41)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0176](../functional_block_test_contact/example/example_0176/README.md) | VBAT0 TESTPOINT_1X3 (unmatched) |
| [B42 · Test contacts · SWC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B42)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0167](../functional_block_test_contact/example/example_0167/README.md) | SWC1 TPB1,27 (unmatched) |
| [B43 · Test contacts · SWC2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B43)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0149](../functional_block_test_contact/example/example_0149/README.md) | SWC2 TPB1,27 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

L2 is a zero-ohm link to U$11. C9 is TBD. Each row has seven through holes with matching edge contacts. SWC1 reaches reset. SWC2 reaches IO0.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

43 blocks · 189 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B18) | QT Py input row | Seven pairs of lands carry A0 to A3, SCL, SDA and TX. RX is on JP3. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B19) | QT Py SPI row | Seven pairs of lands carry MISO, MOSI, SCK, RX, +5V, 3.3V and ground. TX is on JP1. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED1](oomp_normalized/presentation/functional_blocks.html#B21)

Input side · U$15.43

Output side · no further contact on this net
<!-- catalogue-blocks:end -->
