# Adafruit QT Py ESP32 Pico

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_qt_py_esp32_pico_pcb_adafruit_qt_py_esp32_pico_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_qt_py_esp32_pico_pcb_adafruit_qt_py_esp32_pico_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

[![Studio render of the populated PCB](oomp_normalized/presentation/previews/pcb_studio.webp)](oomp_normalized/presentation/images/pcb_studio.png)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## OOMP component placement

[![OOMP component placement](oomp_normalized/presentation/previews/board.webp)](oomp_normalized/presentation/data/generated_data/src/board.png)

## Other board views

| KiCad populated view | Isometric view |
| :---: | :---: |
| [![KiCad populated view](oomp_normalized/presentation/previews/pcb_3d_populated.webp)](oomp_normalized/presentation/images/pcb_3d_populated.png) | [![Isometric view](oomp_normalized/presentation/previews/pcb_isometric.webp)](oomp_normalized/presentation/images/pcb_isometric.png) |

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels | Back pin labels |
| :---: | :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) | ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **21 of 35 eligible references (60.0%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 48 other references. The PCB contains 42 footprints. The last render placed 19 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C6, C8 | 3 | [`electronic_capacitor_0805_22_micro_farad`](https://oom.lt/electronic_capacitor_0805_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C3, C12 | 3 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C5, C11 | 2 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C7, C9 | 2 | [`electronic_capacitor_0402_1_2_pico_farad`](https://oom.lt/electronic_capacitor_0402_1_2_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C19 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1, R2, R3, R7 | 4 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4 | 1 | [`electronic_resistor_0402_22000_ohm`](https://oom.lt/electronic_resistor_0402_22000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5, R6 | 2 | [`electronic_resistor_0402_5100_ohm`](https://oom.lt/electronic_resistor_0402_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U1 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CONN1 | STEMMA_I2C_QTSKINNY | JST_SH4_SKINNY | Component family was inferred, but package size was not. |
| D1 | NSR0320 | SOD-323_MINI | Component family was inferred, but package size was not. |
| D2 | NSR0320 | SOD-323_MINI | Component family was inferred, but package size was not. |
| GND0 | TESTPOINT_MINUS | TESTPOINT_MINUS_1X3MM | No supported OOMP component family could be inferred. |
| IC1 | CP2102N-24 | QFN24_4MM_SMSC | No supported OOMP component family could be inferred. |
| L2 | 2.2nH | _0402 | The exact normalized component is not present in the OOMP parts directory. |
| LED1 | WS2812B_SK6805_1515 | SK6805_1515 | Component family was inferred, but package size was not. |
| Q1 | BOOT0 | BTN_KMR2_4.6X2.8 | Component family was inferred, but package size was not. |
| Q2 | reset | BTN_KMR2_4.6X2.8 | Component family was inferred, but package size was not. |
| Q5 | DUAL NPN | SOT363 | Component family was inferred, but package size was not. |
| VBAT0 | TESTPOINT_PLUS13 | TESTPOINT_PLUS_1X3MM | No supported OOMP component family could be inferred. |
| X1 | 2.4GHz | ANT_2450AT18B100 | No supported OOMP component family could be inferred. |
| X2 | ESP-32-PICO-V3-02 | QFN48_7X7 | No supported OOMP component family could be inferred. |
| X6 | USB TYPE C | USB_C_CUSB31-CFM2AX-01-X | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **503 DRC violations** (342 errors and 161 warnings) and **28 unconnected items**. 17 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-QT-Py-ESP32-Pico-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4edbf9) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_qt_py_esp32_pico_pcb_adafruit_qt_py_esp32_pico_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [esp32](../../navigation/board_pattern/mcu_breakout/esp32/README.md) / [adafruit](../../navigation/board_pattern/mcu_breakout/esp32/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit QT Py ESP32 Pico modules">](oomp_normalized/presentation/module_square.svg)

[Connector](#connector-blocks) | [Communication](#communication-blocks) | [Power supply](#power-supply-blocks) | [Programming](#programming-blocks) | [Controller](#controller-blocks) | [Analog](#analog-blocks) | [Indicator](#indicator-blocks) | [Test](#test-blocks)

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4edbf9&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [adafruit](../../navigation/functional_block/connector/usb/adafruit/README.md) / [adaf_4edbf9](../../navigation/functional_block/connector/usb/adafruit/adaf_4edbf9/README.md) | [X6 USB TYPE C](https://oom.lt/electronic_connector_usb_c_surface_mount_16_pin) (candidate) · [R6 5.1K](https://oom.lt/electronic_resistor_0402_5100_ohm) · [R5 5.1K](https://oom.lt/electronic_resistor_0402_5100_ohm) |
| [B5 · I2C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4edbf9&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [stemma_qt](../../navigation/functional_block/connector/i2c/stemma_qt/README.md) / [adafruit](../../navigation/functional_block/connector/i2c/stemma_qt/adafruit/README.md) / [adaf_4edbf9_b5](../../navigation/functional_block/connector/i2c/stemma_qt/adafruit/adaf_4edbf9_b5/README.md) | CONN1 STEMMA_I2C_QTSKINNY (unmatched) |
| [B11 · Castellated](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4edbf9&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [castellated](../../navigation/functional_block/connector/castellated/README.md) / [adafruit](../../navigation/functional_block/connector/castellated/adafruit/README.md) / [adaf_4edbf9](../../navigation/functional_block/connector/castellated/adafruit/adaf_4edbf9/README.md) | [JP1 HEADER-1X7_CASTEL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) (candidate) |
| [B12 · Castellated](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4edbf9&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [castellated](../../navigation/functional_block/connector/castellated/README.md) / [adafruit](../../navigation/functional_block/connector/castellated/adafruit/README.md) / [adaf_4edbf9_b12](../../navigation/functional_block/connector/castellated/adafruit/adaf_4edbf9_b12/README.md) | [JP3 HEADER-1X7_CASTEL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) (candidate) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Matching](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4edbf9&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [matching](../../navigation/functional_block/communication/radio/matching/README.md) / [adafruit](../../navigation/functional_block/communication/radio/matching/adafruit/README.md) / [adaf_4edbf9_b2](../../navigation/functional_block/communication/radio/matching/adafruit/adaf_4edbf9_b2/README.md) | X1 2.4GHz (unmatched) · [C9 1.2pF](https://oom.lt/electronic_capacitor_0402_1_2_pico_farad) · [L2 2.2nH](https://oom.lt/electronic_inductor_0402_2_2_nano_henry) (candidate) · [C7 1.2pF](https://oom.lt/electronic_capacitor_0402_1_2_pico_farad) |
| [B10 · Cp2102](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4edbf9&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [cp2102](../../navigation/functional_block/communication/usb_uart/cp2102/README.md) / [adafruit](../../navigation/functional_block/communication/usb_uart/cp2102/adafruit/README.md) / [adaf_4edbf9_b10](../../navigation/functional_block/communication/usb_uart/cp2102/adafruit/adaf_4edbf9_b10/README.md) | IC1 CP2102N-24 (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Voltage sense](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4edbf9&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [voltage_sense](../../navigation/functional_block/power_supply/voltage_sense/README.md) / [adafruit](../../navigation/functional_block/power_supply/voltage_sense/adafruit/README.md) / [adaf_4edbf9_b3](../../navigation/functional_block/power_supply/voltage_sense/adafruit/adaf_4edbf9_b3/README.md) | [R7 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) · [R4 22K](https://oom.lt/electronic_resistor_0402_22000_ohm) |
| [B7 · AP2112K-3.3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4edbf9&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/adafruit/README.md) / [adaf_4edbf9_b7](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/adafruit/adaf_4edbf9_b7/README.md) | [U1 AP2112K-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) · [C19 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C1 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) · [C6 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) |
| [B14 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4edbf9&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_4edbf9_b14](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_4edbf9_b14/README.md) | [C11 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B15 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4edbf9&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_4edbf9_b15_revision_2](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_4edbf9_b15_revision_2/README.md) | [C12 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Boot](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4edbf9&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [boot](../../navigation/functional_block/programming/boot/README.md) / [adafruit](../../navigation/functional_block/programming/boot/adafruit/README.md) / [adaf_4edbf9_b4](../../navigation/functional_block/programming/boot/adafruit/adaf_4edbf9_b4/README.md) | Q5 DUAL NPN (unmatched) · [R2 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) · [R3 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) · Q1 BOOT0 (unmatched) · Q2 reset (unmatched) · [C3 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) · [R1 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · ESP-32-PICO-V3-02](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4edbf9&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [esp32](../../navigation/functional_block/controller/microcontroller/esp32/README.md) / [adafruit](../../navigation/functional_block/controller/microcontroller/esp32/adafruit/README.md) / [adaf_4edbf9_b6](../../navigation/functional_block/controller/microcontroller/esp32/adafruit/adaf_4edbf9_b6/README.md) | X2 ESP-32-PICO-V3-02 (unmatched) · [C5 .1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C2 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) · [C8 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4edbf9&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [adafruit](../../navigation/functional_block/analog/diode/adafruit/README.md) / [adaf_4edbf9_b8](../../navigation/functional_block/analog/diode/adafruit/adaf_4edbf9_b8/README.md) | [D1   NSR0320](https://oom.lt/electronic_diode_schottky_sod_323) (candidate) |
| [B9 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4edbf9&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [adafruit](../../navigation/functional_block/analog/diode/adafruit/README.md) / [adaf_4edbf9_b9](../../navigation/functional_block/analog/diode/adafruit/adaf_4edbf9_b9/README.md) | [D2   NSR0320](https://oom.lt/electronic_diode_schottky_sod_323) (candidate) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Addressable led](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4edbf9&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [adafruit](../../navigation/functional_block/indicator/addressable_led/adafruit/README.md) / [adaf_4edbf9_b13](../../navigation/functional_block/indicator/addressable_led/adafruit/adaf_4edbf9_b13/README.md) | LED1 WS2812B_SK6805_1515 (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4edbf9&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_4edbf9_b16](../../navigation/functional_block/test/contact/adafruit/adaf_4edbf9_b16/README.md) | GND0 TESTPOINT_MINUS (unmatched) |
| [B17 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4edbf9&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_4edbf9_b17](../../navigation/functional_block/test/contact/adafruit/adaf_4edbf9_b17/README.md) | VBAT0 TESTPOINT_PLUS13 (unmatched) |
| [B18 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4edbf9&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_4edbf9_b18](../../navigation/functional_block/test/contact/adafruit/adaf_4edbf9_b18/README.md) | SWC1 TPB1,27 (unmatched) |
| [B19 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4edbf9&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_4edbf9_b19_revision_2](../../navigation/functional_block/test/contact/adafruit/adaf_4edbf9_b19_revision_2/README.md) | SWC2 TPB1,27 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

CONN1 uses SDA1 and SCL1 separately from JP1 SDA and SCL. IC1 drives RXD0 and receives TXD0, separate from header UART. Q5 links DTR and RTS to reset and IO0.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

19 blocks · 189 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Q5 value specifies dual NPN but the device and gate pins specify dual N-channel MOSFET. Verify the boot circuit.
<!-- catalogue-blocks:end -->
