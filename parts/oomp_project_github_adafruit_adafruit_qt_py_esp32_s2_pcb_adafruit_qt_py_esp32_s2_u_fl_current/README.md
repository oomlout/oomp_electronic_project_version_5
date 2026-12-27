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

OOMP matched **28 of 43 eligible references (65.1%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 56 other references. The PCB contains 50 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C6, C8 | 3 | [`electronic_capacitor_0805_22_micro_farad`](https://oom.lt/electronic_capacitor_0805_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3, C5, C13, C15, C19, C20 | 7 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C10, C11, C12, C14 | 5 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C16 | 1 | [`electronic_capacitor_0402_100_pico_farad`](https://oom.lt/electronic_capacitor_0402_100_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C17, C18 | 2 | [`electronic_capacitor_0402_16_pico_farad`](https://oom.lt/electronic_capacitor_0402_16_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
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
| D1 | NSR0320 | SOD-323_MINI | Component family was inferred, but package size was not. |
| D2 | NSR0320 | SOD-323_MINI | Component family was inferred, but package size was not. |
| GND0 | TESTPOINT_1X3 | TESTPOINT_RECT_1X3MM | No supported OOMP component family could be inferred. |
| L1 | 2nH | _0402 | The exact normalized component is not present in the OOMP parts directory. |
| L2 | 0 ohm | _0402 | No supported OOMP component family could be inferred. |
| LED1 | WS2812B_SK6805_1515 | SK6805_1515 | Component family was inferred, but package size was not. |
| Q1 | BOOT0 | BTN_KMR2_4.6X2.8 | Component family was inferred, but package size was not. |
| Q2 | reset | BTN_KMR2_4.6X2.8 | Component family was inferred, but package size was not. |
| U$15 | ESP32-S2QFN54 | QFN40P700X700X90-57T400N | No supported OOMP component family could be inferred. |
| VBAT0 | TESTPOINT_1X3 | TESTPOINT_RECT_1X3MM | No supported OOMP component family could be inferred. |
| X6 | USB TYPE C | USB_C_CUSB31-CFM2AX-01-X | Component family was inferred, but package size was not. |
| Y1 | 40MHz | CRYSTAL_2X1.6 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-QT-Py-ESP32-S2-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_qt_py_esp32_s2_pcb_adafruit_qt_py_esp32_s2_u_fl_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [usb](../../navigation/board_pattern/mcu_breakout/usb/README.md) / [adafruit](../../navigation/board_pattern/mcu_breakout/usb/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit QT Py ESP32 S2 u FL modules">](oomp_normalized/presentation/module_square.svg)

[Connector](#connector-blocks) | [Controller](#controller-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Clock](#clock-blocks) | [Indicator](#indicator-blocks) | [Input](#input-blocks) | [Programming](#programming-blocks) | [Rf](#rf-blocks) | [Test](#test-blocks)

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · I2C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [stemma_qt](../../navigation/functional_block/connector/i2c/stemma_qt/README.md) / [adafruit](../../navigation/functional_block/connector/i2c/stemma_qt/adafruit/README.md) / [adaf_6a76ad](../../navigation/functional_block/connector/i2c/stemma_qt/adafruit/adaf_6a76ad/README.md) | CONN1 STEMMA_I2C_QTSKINNY (unmatched) |
| [B17 · Antenna](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [antenna](../../navigation/functional_block/connector/antenna/README.md) / [adafruit](../../navigation/functional_block/connector/antenna/adafruit/README.md) / [adaf_14743f_b17](../../navigation/functional_block/connector/antenna/adafruit/adaf_14743f_b17/README.md) | [U$11 U.FL](https://oom.lt/electronic_connector_u_fl_surface_mount_i_pex_u_fl_r_smt_1) |
| [B18 · Qt py](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [qt_py](../../navigation/functional_block/connector/header/qt_py/README.md) / [adafruit](../../navigation/functional_block/connector/header/qt_py/adafruit/README.md) / [adaf_bb6a49](../../navigation/functional_block/connector/header/qt_py/adafruit/adaf_bb6a49/README.md) | [JP1 HEADER-1X7_CASTEL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |
| [B19 · Qt py](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [qt_py](../../navigation/functional_block/connector/header/qt_py/README.md) / [adafruit](../../navigation/functional_block/connector/header/qt_py/adafruit/README.md) / [adaf_bb6a49_b20](../../navigation/functional_block/connector/header/qt_py/adafruit/adaf_bb6a49_b20/README.md) | [JP3 HEADER-1X7_CASTEL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |
| [B20 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [adafruit](../../navigation/functional_block/connector/usb/adafruit/README.md) / [adaf_bb6a49](../../navigation/functional_block/connector/usb/adafruit/adaf_bb6a49/README.md) | [X6 USB TYPE C](https://oom.lt/electronic_connector_usb_c_surface_mount_16_pin) (candidate) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · ESP32-S2QFN54](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [esp32](../../navigation/functional_block/controller/microcontroller/esp32/README.md) / [adafruit](../../navigation/functional_block/controller/microcontroller/esp32/adafruit/README.md) / [adaf_6a76ad_b2](../../navigation/functional_block/controller/microcontroller/esp32/adafruit/adaf_6a76ad_b2/README.md) | U$15 ESP32-S2QFN54 (unmatched) · [C8 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · AP2112K-3.3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/adafruit/README.md) / [adaf_bb6a49](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/adafruit/adaf_bb6a49/README.md) | [U1 AP2112K-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) · [C1 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) |
| [B23 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_bb6eef](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_bb6eef/README.md) | [C10 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B24 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_bb6eef](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_bb6eef/README.md) | [C11 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B25 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_bb6eef](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_bb6eef/README.md) | [C12 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B26 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_bb6eef](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_bb6eef/README.md) | [C14 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B27 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_bb6eef](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_bb6eef/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B28 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_6a76ad](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_6a76ad/README.md) | [C16 100pF](https://oom.lt/electronic_capacitor_0402_100_pico_farad) |
| [B29 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_181d79](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_181d79/README.md) | [C13 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B30 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_181d79](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_181d79/README.md) | [C15 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B31 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_181d79](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_181d79/README.md) | [C19 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B32 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_181d79](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_181d79/README.md) | [C2 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B33 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_181d79](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_181d79/README.md) | [C5 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B34 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_bb6a49_b30](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_bb6a49_b30/README.md) | [C6 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) |
| [B35 · Inductor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [inductor](../../navigation/functional_block/power_supply/inductor/README.md) / [adafruit](../../navigation/functional_block/power_supply/inductor/adafruit/README.md) / [adaf_bb6a49_b32](../../navigation/functional_block/power_supply/inductor/adafruit/adaf_bb6a49_b32/README.md) | [L1 2nH](https://oom.lt/electronic_inductor_0402_2_nano_henry) (candidate) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_bb6a49](../../navigation/functional_block/analog/capacitor/adafruit/adaf_bb6a49/README.md) | [C18 16pF](https://oom.lt/electronic_capacitor_0402_16_pico_farad) |
| [B5 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_6a76ad](../../navigation/functional_block/analog/capacitor/adafruit/adaf_6a76ad/README.md) | [C20 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B6 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_bb6a49_b5](../../navigation/functional_block/analog/capacitor/adafruit/adaf_bb6a49_b5/README.md) | [C3 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B7 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_6a76ad_b7_revision_2](../../navigation/functional_block/analog/capacitor/adafruit/adaf_6a76ad_b7_revision_2/README.md) | C7 TBD (unmatched) |
| [B8 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [adafruit](../../navigation/functional_block/analog/diode/adafruit/README.md) / [adaf_181d79](../../navigation/functional_block/analog/diode/adafruit/adaf_181d79/README.md) | [D1   NSR0320](https://oom.lt/electronic_diode_schottky_sod_323) (candidate) |
| [B9 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [adafruit](../../navigation/functional_block/analog/diode/adafruit/README.md) / [adaf_4edbf9](../../navigation/functional_block/analog/diode/adafruit/adaf_4edbf9/README.md) | [D2   NSR0320](https://oom.lt/electronic_diode_schottky_sod_323) (candidate) |
| [B10 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_6a76ad](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_6a76ad/README.md) | [R2 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B11 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_6a76ad_b12](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_6a76ad_b12/README.md) | [R17 1Meg](https://oom.lt/electronic_resistor_0402_1000000_ohm) |
| [B12 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_4cf6f1_b20](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_4cf6f1_b20/README.md) | [R5 5.1K](https://oom.lt/electronic_resistor_0402_5100_ohm) |
| [B13 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_4cf6f1_b21](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_4cf6f1_b21/README.md) | [R6 5.1K](https://oom.lt/electronic_resistor_0402_5100_ohm) |
| [B14 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_6a76ad](../../navigation/functional_block/analog/resistor/adafruit/adaf_6a76ad/README.md) | [R3 0](https://oom.lt/electronic_resistor_0402_0_ohm) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Crystal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [adafruit](../../navigation/functional_block/clock/crystal/adafruit/README.md) / [adaf_6a76ad](../../navigation/functional_block/clock/crystal/adafruit/adaf_6a76ad/README.md) | Y1 40MHz (unmatched) |
| [B16 · Load capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [load_capacitor](../../navigation/functional_block/clock/load_capacitor/README.md) / [adafruit](../../navigation/functional_block/clock/load_capacitor/adafruit/README.md) / [adaf_6a76ad](../../navigation/functional_block/clock/load_capacitor/adafruit/adaf_6a76ad/README.md) | [C17 16pF](https://oom.lt/electronic_capacitor_0402_16_pico_farad) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [adafruit](../../navigation/functional_block/indicator/status/adafruit/README.md) / [adaf_6a76ad](../../navigation/functional_block/indicator/status/adafruit/adaf_6a76ad/README.md) | LED1 WS2812B_SK6805_1515 (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_6a76ad](../../navigation/functional_block/input/switch/adafruit/adaf_6a76ad/README.md) | Q1 BOOT0 (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B36 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [adafruit](../../navigation/functional_block/programming/reset/adafruit/README.md) / [adaf_94dc81](../../navigation/functional_block/programming/reset/adafruit/adaf_94dc81/README.md) | Q2 reset (unmatched) |
| [B37 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [adafruit](../../navigation/functional_block/programming/reset_bias/adafruit/README.md) / [adaf_4b4266](../../navigation/functional_block/programming/reset_bias/adafruit/adaf_4b4266/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |

### Rf blocks

| Circuit and taxonomy | Components |
|---|---|
| [B38 · Matching capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [rf](../../navigation/functional_block/rf/README.md) / [matching_capacitor](../../navigation/functional_block/rf/matching_capacitor/README.md) / [adafruit](../../navigation/functional_block/rf/matching_capacitor/adafruit/README.md) / [adaf_14743f](../../navigation/functional_block/rf/matching_capacitor/adafruit/adaf_14743f/README.md) | C9 TBD (unmatched) |
| [B39 · Matching link](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [rf](../../navigation/functional_block/rf/README.md) / [matching_link](../../navigation/functional_block/rf/matching_link/README.md) / [adafruit](../../navigation/functional_block/rf/matching_link/adafruit/README.md) / [adaf_14743f](../../navigation/functional_block/rf/matching_link/adafruit/adaf_14743f/README.md) | L2 0 ohm (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B40 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_00ebb6_b9](../../navigation/functional_block/test/contact/adafruit/adaf_00ebb6_b9/README.md) | GND0 TESTPOINT_1X3 (unmatched) |
| [B41 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B41)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_6a76ad](../../navigation/functional_block/test/contact/adafruit/adaf_6a76ad/README.md) | VBAT0 TESTPOINT_1X3 (unmatched) |
| [B42 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B42)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_5fe10d_b14](../../navigation/functional_block/test/contact/adafruit/adaf_5fe10d_b14/README.md) | SWC1 TPB1,27 (unmatched) |
| [B43 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B43)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_4edbf9_b19](../../navigation/functional_block/test/contact/adafruit/adaf_4edbf9_b19/README.md) | SWC2 TPB1,27 (unmatched) |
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
