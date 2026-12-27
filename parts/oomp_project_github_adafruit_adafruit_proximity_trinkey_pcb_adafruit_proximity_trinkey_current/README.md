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

OOMP matched **8 of 13 eligible references (61.5%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 31 other references. The PCB contains 22 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C3, C8 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C5 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U1 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U3 | 1 | [`electronic_sensor_apds_9960_broadcom_apds_9960`](https://oom.lt/electronic_sensor_apds_9960_broadcom_apds_9960) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CN1 | USB A | USBA_PCB | Component family was inferred, but package size was not. |
| IC3 | ATSAMD21E | QFN32_5MM | No supported OOMP component family could be inferred. |
| LED1 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| LED2 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| Q2 | reset | BTN_KMR2_4.6X2.8 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Proximity-Trinkey-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abd199) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_proximity_trinkey_pcb_adafruit_proximity_trinkey_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor_interface](../../navigation/board_pattern/sensor_interface/README.md) / [usb](../../navigation/board_pattern/sensor_interface/usb/README.md) / [adafruit](../../navigation/board_pattern/sensor_interface/usb/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Proximity Trinkey modules">](oomp_normalized/presentation/module_square.svg)

[Indicator](#indicator-blocks) | [Communication](#communication-blocks) | [Controller](#controller-blocks) | [Power supply](#power-supply-blocks) | [Sensor](#sensor-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks) | [Programming](#programming-blocks) | [Test](#test-blocks)

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Two pixels](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abd199&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [adafruit](../../navigation/functional_block/indicator/addressable_led/adafruit/README.md) / [adaf_abd199](../../navigation/functional_block/indicator/addressable_led/adafruit/adaf_abd199/README.md) | LED2 WS2812B3535 (unmatched) · LED1 WS2812B3535 (unmatched) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abd199&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [adafruit](../../navigation/functional_block/communication/i2c/pullups/adafruit/README.md) / [adaf_abd199](../../navigation/functional_block/communication/i2c/pullups/adafruit/adaf_abd199/README.md) | [R1 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R2 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · ATSAMD21E](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abd199&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atsamd21e](../../navigation/functional_block/controller/microcontroller/atsamd21e/README.md) / [adafruit](../../navigation/functional_block/controller/microcontroller/atsamd21e/adafruit/README.md) / [adaf_abd199](../../navigation/functional_block/controller/microcontroller/atsamd21e/adafruit/adaf_abd199/README.md) | IC3 ATSAMD21E (unmatched) · [C5 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · AP2112K-3.3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abd199&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/adafruit/README.md) / [adaf_94dc81](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/adafruit/adaf_94dc81/README.md) | [U1 AP2112K-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) · [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C8 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B9 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abd199&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_ea3f5a](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_ea3f5a/README.md) | [C4 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · APDS-9960](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abd199&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [optical](../../navigation/functional_block/sensor/optical/README.md) / [apds9960](../../navigation/functional_block/sensor/optical/apds9960/README.md) / [adafruit](../../navigation/functional_block/sensor/optical/apds9960/adafruit/README.md) / [adaf_abd199](../../navigation/functional_block/sensor/optical/apds9960/adafruit/adaf_abd199/README.md) | [U3 APDS-9960](https://oom.lt/electronic_sensor_apds_9960_broadcom_apds_9960) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abd199&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [adafruit](../../navigation/functional_block/connector/usb/adafruit/README.md) / [adaf_997a33](../../navigation/functional_block/connector/usb/adafruit/adaf_997a33/README.md) | CN1 USB A (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Touch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abd199&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [touch](../../navigation/functional_block/input/touch/README.md) / [adafruit](../../navigation/functional_block/input/touch/adafruit/README.md) / [adaf_abd199](../../navigation/functional_block/input/touch/adafruit/adaf_abd199/README.md) | TP1 TESTPOINTROUND1.5MMNO (unmatched) |
| [B8 · Touch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abd199&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [touch](../../navigation/functional_block/input/touch/README.md) / [adafruit](../../navigation/functional_block/input/touch/adafruit/README.md) / [adaf_abd199_b8](../../navigation/functional_block/input/touch/adafruit/adaf_abd199_b8/README.md) | TP2 TESTPOINTROUND1.5MMNO (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abd199&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [adafruit](../../navigation/functional_block/programming/reset/adafruit/README.md) / [adaf_94dc81](../../navigation/functional_block/programming/reset/adafruit/adaf_94dc81/README.md) | Q2 reset (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abd199&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_94dc81](../../navigation/functional_block/test/contact/adafruit/adaf_94dc81/README.md) | SWC0 TPTP15R (unmatched) |
| [B12 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abd199&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_94dc81_b8](../../navigation/functional_block/test/contact/adafruit/adaf_94dc81_b8/README.md) | RST0 TPTP16R (unmatched) |
| [B13 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abd199&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_94dc81_b9](../../navigation/functional_block/test/contact/adafruit/adaf_94dc81_b9/README.md) | SWD0 TPTP16R (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

APDS-9960 shares SCL and SDA with IC3 and has a dedicated INT line. TP1 and TP2 are touch inputs. SWC0, SWD0 and RST0 expose programming signals.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

13 blocks · 79 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
