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
| IC3 | ATSAMD21E | QFN32_5MM | No supported OOMP component family could be inferred. |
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

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor_breakout](../../navigation/board_pattern/sensor_breakout/README.md) / [usb](../../navigation/board_pattern/sensor_breakout/usb/README.md) / [adafruit](../../navigation/board_pattern/sensor_breakout/usb/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit SHT4x Trinkey modules">](oomp_normalized/presentation/module_square.svg)

[Controller](#controller-blocks) | [Power supply](#power-supply-blocks) | [Communication](#communication-blocks) | [Sensor](#sensor-blocks) | [Connector](#connector-blocks) | [Indicator](#indicator-blocks) | [Programming](#programming-blocks) | [Test](#test-blocks)

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Atsamd21e](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31c2ca&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atsamd21e](../../navigation/functional_block/controller/microcontroller/atsamd21e/README.md) / [adafruit](../../navigation/functional_block/controller/microcontroller/atsamd21e/adafruit/README.md) / [adaf_31c2ca](../../navigation/functional_block/controller/microcontroller/atsamd21e/adafruit/adaf_31c2ca/README.md) | IC3 ATSAMD21E (unmatched) · [C4 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C5 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Ap2127](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31c2ca&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2127](../../navigation/functional_block/power_supply/linear_regulator/ap2127/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/ap2127/adafruit/README.md) / [adaf_7db4f9](../../navigation/functional_block/power_supply/linear_regulator/ap2127/adafruit/adaf_7db4f9/README.md) | [U1 AP2127K-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1) · [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C8 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31c2ca&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [adafruit](../../navigation/functional_block/communication/i2c/pullups/adafruit/README.md) / [adaf_31c2ca](../../navigation/functional_block/communication/i2c/pullups/adafruit/adaf_31c2ca/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) · [R2 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · SHT4X_](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31c2ca&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [environmental](../../navigation/functional_block/sensor/environmental/README.md) / [sht4](../../navigation/functional_block/sensor/environmental/sht4/README.md) / [adafruit](../../navigation/functional_block/sensor/environmental/sht4/adafruit/README.md) / [adaf_31c2ca](../../navigation/functional_block/sensor/environmental/sht4/adafruit/adaf_31c2ca/README.md) | X1 SHT4X_ (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31c2ca&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [adafruit](../../navigation/functional_block/connector/usb/adafruit/README.md) / [adaf_31c2ca](../../navigation/functional_block/connector/usb/adafruit/adaf_31c2ca/README.md) | CN1 DNP (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Addressable led](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31c2ca&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [adafruit](../../navigation/functional_block/indicator/addressable_led/adafruit/README.md) / [adaf_31c2ca](../../navigation/functional_block/indicator/addressable_led/adafruit/adaf_31c2ca/README.md) | LED1 WS2812B_SK6805_1515 (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31c2ca&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [adafruit](../../navigation/functional_block/programming/reset/adafruit/README.md) / [adaf_7db4f9](../../navigation/functional_block/programming/reset/adafruit/adaf_7db4f9/README.md) | RESET0 RKB (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31c2ca&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_31c2ca](../../navigation/functional_block/test/contact/adafruit/adaf_31c2ca/README.md) | TP1 DNP (unmatched) |
| [B9 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31c2ca&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_94dc81](../../navigation/functional_block/test/contact/adafruit/adaf_94dc81/README.md) | SWC0 TPTP15R (unmatched) |
| [B10 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31c2ca&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_94dc81_b8](../../navigation/functional_block/test/contact/adafruit/adaf_94dc81_b8/README.md) | RST0 TPTP16R (unmatched) |
| [B11 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31c2ca&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_94dc81_b9](../../navigation/functional_block/test/contact/adafruit/adaf_94dc81_b9/README.md) | SWD0 TPTP16R (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

X1 shares pulled-up SDA and SCL with IC3. PA03 drives LED1. SWC0 and SWD0 expose debug. CN1 and TP1 are marked DNP.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

11 blocks · 70 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
