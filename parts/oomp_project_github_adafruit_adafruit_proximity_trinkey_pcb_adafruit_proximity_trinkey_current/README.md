# Adafruit Proximity Trinkey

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

OOMP matched **9 of 13 eligible references (69.2%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 31 other references. The PCB contains 22 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C3, C8 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C5 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q2 | 1 | [`electronic_switch_tactile_surface_mount_ck_kmr221nglfs`](https://oom.lt/electronic_switch_tactile_surface_mount_ck_kmr221nglfs) | KMR2 contact map consistent, probable geometry. Representative family only. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U1 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U3 | 1 | [`electronic_sensor_apds_9960_broadcom_apds_9960`](https://oom.lt/electronic_sensor_apds_9960_broadcom_apds_9960) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CN1 | USB A | USBA_PCB | Component family was inferred, but package size was not. |
| IC3 | ATSAMD21E | QFN32_5MM | Flash size and revision unspecified |
| LED1 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| LED2 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Proximity-Trinkey-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abd199) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_proximity_trinkey_pcb_adafruit_proximity_trinkey_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [optical](../../navigation/board_pattern/sensor/optical/README.md) / [proximity](../../navigation/board_pattern/sensor/optical/proximity/README.md) / [example_0008](../board_pattern_sensor_optical_proximity/example/example_0008/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit Proximity Trinkey modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0688/README.md) · [USB data](../interface_digital_usb/example/example_0247/README.md) · [SWD](../interface_programming_swd/example/example_0101/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0318/README.md) · [USB receptacle](../component_role_connector_usb_receptacle/example/example_0192/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0390/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0419/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0549/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0220/README.md) |

[Addressable LED](#circuit-1) | [Pullups · I²C](#circuit-2) | [Microcontroller](#circuit-3) | [Linear regulator](#circuit-4) | [Optical sensor](#circuit-5) | [USB](#circuit-6) | [Touch](#circuit-7) | [3.3V rail bypass](#circuit-8) | [Reset](#circuit-9) | [Test contacts](#circuit-10)

<a name="circuit-1"></a>
### Addressable LED · LED2 · WS2812B3535

The LED receives colour and brightness data through its control input.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Addressable LED · LED2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abd199&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [example_0068](../functional_block_indicator_addressable_led/example/example_0068/README.md) | LED2 WS2812B3535 (unmatched) · LED1 WS2812B3535 (unmatched) |

<a name="circuit-2"></a>
### Pullups · I²C · R1 · 4.7K

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Pullups · I²C · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abd199&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0055](../functional_block_communication_i2c_pullups/example/example_0055/README.md) | [R1 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R2 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) |

<a name="circuit-3"></a>
### Microcontroller · IC3 · ATSAMD21E

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Microcontroller · IC3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abd199&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atsamd21e](../../navigation/functional_block/controller/microcontroller/atsamd21e/README.md) / [example_0009](../functional_block_controller_microcontroller_atsamd21e/example/example_0009/README.md) | [IC3 ATSAMD21E](https://oom.lt/electronic_ic_microcontroller_arm_cortex_m0_plus_qfn_32_microchip_atsamd21e18a_mu) (candidate) · [C5 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-4"></a>
### Linear regulator · U1 · AP2112K-3.3

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Linear regulator · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abd199&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) / [example_0041](../functional_block_power_supply_linear_regulator_ap2112k/example/example_0041/README.md)<br>↳ Input bypass · C3 10uF · VBUS to GND<br>↳ Output bypass · C8 10uF · 3.3V to GND | [U1 AP2112K-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) · [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C8 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-5"></a>
### Optical sensor · U3 · APDS-9960

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Optical sensor · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abd199&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [optical](../../navigation/functional_block/sensor/optical/README.md) / [apds9960](../../navigation/functional_block/sensor/optical/apds9960/README.md) / [example_0005](../functional_block_sensor_optical_apds9960/example/example_0005/README.md) | [U3 APDS-9960](https://oom.lt/electronic_sensor_apds_9960_broadcom_apds_9960) |

<a name="circuit-6"></a>
### USB · CN1 · USB A

| Circuit and taxonomy | Components |
|---|---|
| [B6 · USB · CN1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abd199&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0107](../functional_block_connector_usb/example/example_0107/README.md) | CN1 USB A (unmatched) |

<a name="circuit-7"></a>
### Touch · 2 × TESTPOINTROUND1.5MMNO

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Touch · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abd199&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [touch](../../navigation/functional_block/input/touch/README.md) / [example_0004](../functional_block_input_touch/example/example_0004/README.md) | TP1 TESTPOINTROUND1.5MMNO (unmatched) |
| [B8 · Touch · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abd199&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [touch](../../navigation/functional_block/input/touch/README.md) / [example_0005](../functional_block_input_touch/example/example_0005/README.md) | TP2 TESTPOINTROUND1.5MMNO (unmatched) |

<a name="circuit-8"></a>
### 3.3V rail bypass · C4 · 1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B9 · 3.3V rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abd199&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0752](../functional_block_power_supply_bypass/example/example_0752/README.md) | [C4 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-9"></a>
### Reset · Q2 · reset

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Reset · Q2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abd199&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0054](../functional_block_programming_reset/example/example_0054/README.md) | [Q2 reset](https://oom.lt/electronic_switch_tactile_surface_mount_ck_kmr221nglfs) |

<a name="circuit-10"></a>
### Test contacts · 2 × TPTP16R · TPTP15R

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Test contacts · SWC0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abd199&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0259](../functional_block_test_contact/example/example_0259/README.md) | SWC0 TPTP15R (unmatched) |
| [B12 · Test contacts · RST0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abd199&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0260](../functional_block_test_contact/example/example_0260/README.md) | RST0 TPTP16R (unmatched) |
| [B13 · Test contacts · SWD0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abd199&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0261](../functional_block_test_contact/example/example_0261/README.md) | SWD0 TPTP16R (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

APDS-9960 shares SCL and SDA with IC3 and has a dedicated INT line. TP1 and TP2 are touch inputs. SWC0, SWD0 and RST0 expose programming signals.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

13 blocks · 79 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
