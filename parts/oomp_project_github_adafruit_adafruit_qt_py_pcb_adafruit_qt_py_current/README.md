# Adafruit QT Py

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

OOMP matched **10 of 17 eligible references (58.8%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 37 other references. The PCB contains 27 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C8 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3 | 2 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R5, R6 | 3 | [`electronic_resistor_0402_5100_ohm`](https://oom.lt/electronic_resistor_0402_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U1 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CONN1 | STEMMA_I2C_QTSKINNY | JST_SH4_SKINNY | Component family was inferred, but package size was not. |
| D1 | NSR0320 | SOD-323_MINI | Component family was inferred, but package size was not. |
| IC3 | ATSAMD21E | QFN32_5MM | No supported OOMP component family could be inferred. |
| LED1 | WS2812B_SK6805_1515 | SK6805_1515 | Component family was inferred, but package size was not. |
| Q2 | reset | BTN_KMR2_4.6X2.8 | Component family was inferred, but package size was not. |
| U2 | SPIFLASH_8PIN | SOIC8_150MIL | No supported OOMP component family could be inferred. |
| X6 | USB TYPE C | USB_C_CUSB31-CFM2AX-01-X | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-QT-Py-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=181d79) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_qt_py_pcb_adafruit_qt_py_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [samd](../../navigation/board_pattern/mcu_breakout/samd/README.md) / [adafruit](../../navigation/board_pattern/mcu_breakout/samd/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit QT Py modules">](oomp_normalized/presentation/module_square.svg)

[Connector](#connector-blocks) | [Memory](#memory-blocks) | [Controller](#controller-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Indicator](#indicator-blocks) | [Programming](#programming-blocks) | [Test](#test-blocks)

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=181d79&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [adafruit](../../navigation/functional_block/connector/usb/adafruit/README.md) / [adaf_181d79](../../navigation/functional_block/connector/usb/adafruit/adaf_181d79/README.md) | [X6 USB TYPE C](https://oom.lt/electronic_connector_usb_c_surface_mount_16_pin) (candidate) · [R6 5.1K](https://oom.lt/electronic_resistor_0402_5100_ohm) · [R5 5.1K](https://oom.lt/electronic_resistor_0402_5100_ohm) |
| [B3 · I2C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=181d79&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [stemma_qt](../../navigation/functional_block/connector/i2c/stemma_qt/README.md) / [adafruit](../../navigation/functional_block/connector/i2c/stemma_qt/adafruit/README.md) / [adaf_4b4266](../../navigation/functional_block/connector/i2c/stemma_qt/adafruit/adaf_4b4266/README.md) | CONN1 STEMMA_I2C_QTSKINNY (unmatched) |
| [B7 · Castellated](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=181d79&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [castellated](../../navigation/functional_block/connector/castellated/README.md) / [adafruit](../../navigation/functional_block/connector/castellated/adafruit/README.md) / [adaf_181d79](../../navigation/functional_block/connector/castellated/adafruit/adaf_181d79/README.md) | [JP1 HEADER-1X7_CASTEL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) (candidate) |
| [B8 · Castellated](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=181d79&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [castellated](../../navigation/functional_block/connector/castellated/README.md) / [adafruit](../../navigation/functional_block/connector/castellated/adafruit/README.md) / [adaf_181d79_b8](../../navigation/functional_block/connector/castellated/adafruit/adaf_181d79_b8/README.md) | [JP3 HEADER-1X7_CASTEL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) (candidate) |

### Memory blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Flash](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=181d79&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [flash](../../navigation/functional_block/memory/flash/README.md) / [adafruit](../../navigation/functional_block/memory/flash/adafruit/README.md) / [adaf_181d79](../../navigation/functional_block/memory/flash/adafruit/adaf_181d79/README.md) | U2 SPIFLASH_8PIN (unmatched) · [R1 5.1K](https://oom.lt/electronic_resistor_0402_5100_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · ATSAMD21E](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=181d79&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atsamd21e](../../navigation/functional_block/controller/microcontroller/atsamd21e/README.md) / [adafruit](../../navigation/functional_block/controller/microcontroller/atsamd21e/adafruit/README.md) / [adaf_181d79](../../navigation/functional_block/controller/microcontroller/atsamd21e/adafruit/adaf_181d79/README.md) | IC3 ATSAMD21E (unmatched) · [C3 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · AP2112K-3.3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=181d79&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/adafruit/README.md) / [adaf_181d79](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/adafruit/adaf_181d79/README.md) | [U1 AP2112K-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C8 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B10 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=181d79&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_181d79](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_181d79/README.md) | [C2 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=181d79&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [adafruit](../../navigation/functional_block/analog/diode/adafruit/README.md) / [adaf_181d79](../../navigation/functional_block/analog/diode/adafruit/adaf_181d79/README.md) | [D1   NSR0320](https://oom.lt/electronic_diode_schottky_sod_323) (candidate) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Addressable led](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=181d79&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [adafruit](../../navigation/functional_block/indicator/addressable_led/adafruit/README.md) / [adaf_1f2a53](../../navigation/functional_block/indicator/addressable_led/adafruit/adaf_1f2a53/README.md) | LED1 WS2812B_SK6805_1515 (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=181d79&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [adafruit](../../navigation/functional_block/programming/reset/adafruit/README.md) / [adaf_94dc81](../../navigation/functional_block/programming/reset/adafruit/adaf_94dc81/README.md) | Q2 reset (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=181d79&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_181d79](../../navigation/functional_block/test/contact/adafruit/adaf_181d79/README.md) | TP1 TESTPOINT_1X3 (unmatched) |
| [B13 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=181d79&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_00ebb6_b9](../../navigation/functional_block/test/contact/adafruit/adaf_00ebb6_b9/README.md) | TP2 TESTPOINT_1X3 (unmatched) |
| [B14 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=181d79&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_181d79_b14](../../navigation/functional_block/test/contact/adafruit/adaf_181d79_b14/README.md) | SWC0 TPB1,27 (unmatched) |
| [B15 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=181d79&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_5fe10d_b14](../../navigation/functional_block/test/contact/adafruit/adaf_5fe10d_b14/README.md) | SWC1 TPB1,27 (unmatched) |
| [B16 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=181d79&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_181d79_b16](../../navigation/functional_block/test/contact/adafruit/adaf_181d79_b16/README.md) | SWD0 TPB1,27 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1 shares SDA and SCL with CONN1. JP3 exposes SPI separately from U2 on MISO2, MOSI2 and SCK2. SWC1 is reset while SWC0 is the debug clock.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

16 blocks · 121 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
