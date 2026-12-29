# Adafruit SHT4x Trinkey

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

OOMP matched **7 of 11 eligible references (63.6%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 37 other references. The PCB contains 28 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C3, C8 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C5 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U1 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC3 | ATSAMD21E | QFN32_5MM | Flash size and revision unspecified |
| LED1 | WS2812B_SK6805_1515 | SK6805_1515 | Component family was inferred, but package size was not. |
| RESET0 | RKB | BTN_RKB2_4.6X2.8 | PCB pad count or mounting type conflicts with the inferred part. |
| X1 | SHT4X_ | SHT4X | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-SHT4x-Trinkey-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31c2ca) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_sht4x_trinkey_pcb_adafruit_sht4x_trinkey_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [environmental](../../navigation/board_pattern/sensor/environmental/README.md) / [humidity](../../navigation/board_pattern/sensor/environmental/humidity/README.md) / [example_0004](../board_pattern_sensor_environmental_humidity/example/example_0004/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit SHT4x Trinkey modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0209/README.md) · [USB data](../interface_digital_usb/example/example_0070/README.md) · [SWD](../interface_programming_swd/example/example_0029/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0091/README.md) · [USB receptacle](../component_role_connector_usb_receptacle/example/example_0056/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0115/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0185/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0120/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0158/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0064/README.md) |

[Microcontroller](#circuit-1) | [Linear regulator](#circuit-2) | [Pullups · I²C](#circuit-3) | [Environmental sensor](#circuit-4) | [USB](#circuit-5) | [Addressable LED](#circuit-6) | [Reset](#circuit-7) | [Test contacts](#circuit-8)

<a name="circuit-1"></a>
### Microcontroller · IC3 · ATSAMD21E

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Microcontroller · IC3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31c2ca&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atsamd21e](../../navigation/functional_block/controller/microcontroller/atsamd21e/README.md) / [example_0002](../functional_block_controller_microcontroller_atsamd21e/example/example_0002/README.md)<br>↳ Local bypass · C4 1uF · 3.3V to GND | [IC3 ATSAMD21E](https://oom.lt/electronic_ic_microcontroller_arm_cortex_m0_plus_qfn_32_microchip_atsamd21e18a_mu) (candidate) · [C4 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C5 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-2"></a>
### Linear regulator · U1 · AP2127K-3.3

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Linear regulator · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31c2ca&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2127](../../navigation/functional_block/power_supply/linear_regulator/ap2127/README.md) / [example_0016](../functional_block_power_supply_linear_regulator_ap2127/example/example_0016/README.md)<br>↳ Input bypass · C3 10uF · VBUS to GND<br>↳ Output bypass · C8 10uF · 3.3V to GND | [U1 AP2127K-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1) · [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C8 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-3"></a>
### Pullups · I²C · R1 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Pullups · I²C · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31c2ca&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0014](../functional_block_communication_i2c_pullups/example/example_0014/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) · [R2 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |

<a name="circuit-4"></a>
### Environmental sensor · X1 · SHT4X_

The sensor measures environmental conditions and makes the readings available to the host.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Environmental sensor · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31c2ca&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [environmental](../../navigation/functional_block/sensor/environmental/README.md) / [sht4](../../navigation/functional_block/sensor/environmental/sht4/README.md) / [example_0001](../functional_block_sensor_environmental_sht4/example/example_0001/README.md) | X1 SHT4X_ (unmatched) |

<a name="circuit-5"></a>
### USB · CN1 · DNP

| Circuit and taxonomy | Components |
|---|---|
| [B5 · USB · CN1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31c2ca&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0029](../functional_block_connector_usb/example/example_0029/README.md) | CN1 DNP (unmatched) |

<a name="circuit-6"></a>
### Addressable LED · LED1 · WS2812B_SK6805_1515

The LED receives colour and brightness data through its control input.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Addressable LED · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31c2ca&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [example_0010](../functional_block_indicator_addressable_led/example/example_0010/README.md) | LED1 WS2812B_SK6805_1515 (unmatched) |

<a name="circuit-7"></a>
### Reset · RESET0 · RKB

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Reset · RESET0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31c2ca&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0048](../functional_block_programming_reset/example/example_0048/README.md) | RESET0 RKB (unmatched) |

<a name="circuit-8"></a>
### Test contacts · 2 × TPTP16R · DNP + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31c2ca&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0079](../functional_block_test_contact/example/example_0079/README.md) | TP1 DNP (unmatched) |
| [B9 · Test contacts · SWC0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31c2ca&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0259](../functional_block_test_contact/example/example_0259/README.md) | SWC0 TPTP15R (unmatched) |
| [B10 · Test contacts · RST0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31c2ca&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0260](../functional_block_test_contact/example/example_0260/README.md) | RST0 TPTP16R (unmatched) |
| [B11 · Test contacts · SWD0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31c2ca&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0261](../functional_block_test_contact/example/example_0261/README.md) | SWD0 TPTP16R (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

X1 shares pulled-up SDA and SCL with IC3. PA03 drives LED1. SWC0 and SWD0 expose debug. CN1 and TP1 are marked DNP.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

11 blocks · 70 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
