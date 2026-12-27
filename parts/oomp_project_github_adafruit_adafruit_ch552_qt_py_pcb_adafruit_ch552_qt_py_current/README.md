# Adafruit CH552 QT Py

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_ch552_qt_py_pcb_adafruit_ch552_qt_py_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_ch552_qt_py_pcb_adafruit_ch552_qt_py_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **12 of 21 eligible references (57.1%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 51 other references. The PCB contains 44 footprints. The last render placed 10 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C8 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C3, C4 | 3 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1, R2 | 2 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5, R6 | 2 | [`electronic_resistor_0402_5100_ohm`](https://oom.lt/electronic_resistor_0402_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U1 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| B1 | BTN_RST | BTN_RKB2_4.6X2.8 | No supported OOMP component family could be inferred. |
| B2 | BTN_BOOT | BTN_RKB2_4.6X2.8 | No supported OOMP component family could be inferred. |
| CONN1 | STEMMA_I2C_QTSKINNY | JST_SH4_SKINNY | Component family was inferred, but package size was not. |
| D1 | NSR0320 | SOD-323_MINI | Component family was inferred, but package size was not. |
| IC1 | CH552PP | QFN16_3MM | No supported OOMP component family could be inferred. |
| LED1 | WS2812B_SK6805_1515 | SK6805_1515 | Component family was inferred, but package size was not. |
| TP1 | TESTPOINT_PLUS13 | TESTPOINT_PLUS_1X3MM | No supported OOMP component family could be inferred. |
| TP2 | TESTPOINT_MINUS | TESTPOINT_MINUS_1X3MM | No supported OOMP component family could be inferred. |
| X6 | USB TYPE C | USB_C_CUSB31-CFM2AX-01-X | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **322 DRC violations** (224 errors and 98 warnings) and **22 unconnected items**. 12 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-CH552-QT-Py-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fe10d) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_ch552_qt_py_pcb_adafruit_ch552_qt_py_current/functional_blocks.html)

Proposed pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [usb_c](../../navigation/board_pattern/mcu_breakout/usb_c/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit CH552 QT Py modules">](oomp_normalized/presentation/module_square.svg)

USB and programmable I/O serve IC1. Its pin 8 drives LED1 on NEOPIX. The pixel is an indicator. D1 feeds +5 V from VBUS and U1 produces 3.3 V.

[Controller](#controller-blocks) | [Power](#power-supply-blocks) | [Connections](#connector-blocks) | [Programming](#programming-blocks) | [Indicator](#indicator-blocks) | [Test](#test-blocks)

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · CH552](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fe10d&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [ch552](../../navigation/functional_block/controller/microcontroller/ch552/README.md) / [adafruit](../../navigation/functional_block/controller/microcontroller/ch552/adafruit/README.md) / [adaf_5fe10d](../../navigation/functional_block/controller/microcontroller/ch552/adafruit/adaf_5fe10d/README.md) | IC1 CH552PP (unmatched) · [C2 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fe10d&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [adafruit](../../navigation/functional_block/analog/diode/adafruit/README.md) / [adaf_5fe10d](../../navigation/functional_block/analog/diode/adafruit/adaf_5fe10d/README.md) | [D1 NSR0320](https://oom.lt/electronic_diode_schottky_sod_323) (candidate) |
| [B6 · Regulator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fe10d&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/adafruit/README.md) / [adaf_5fe10d](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/adafruit/adaf_5fe10d/README.md) | [U1 AP2112K-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C3 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B11 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fe10d&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_764437_b16](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_764437_b16/README.md) | [C8 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · USB-C](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fe10d&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [adafruit](../../navigation/functional_block/connector/usb/adafruit/README.md) / [adaf_5fe10d](../../navigation/functional_block/connector/usb/adafruit/adaf_5fe10d/README.md) | [X6 USB TYPE C](https://oom.lt/electronic_connector_usb_c_surface_mount_16_pin) (candidate) · [R6 5.1K](https://oom.lt/electronic_resistor_0402_5100_ohm) · [R5 5.1K](https://oom.lt/electronic_resistor_0402_5100_ohm) |
| [B4 · STEMMA QT](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fe10d&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [stemma_qt](../../navigation/functional_block/connector/i2c/stemma_qt/README.md) / [adafruit](../../navigation/functional_block/connector/i2c/stemma_qt/adafruit/README.md) / [adaf_5fe10d](../../navigation/functional_block/connector/i2c/stemma_qt/adafruit/adaf_5fe10d/README.md) | CONN1 STEMMA_I2C_QTSKINNY (unmatched) |
| [B8 · I/O A](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fe10d&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [castellated](../../navigation/functional_block/connector/castellated/README.md) / [adafruit](../../navigation/functional_block/connector/castellated/adafruit/README.md) / [adaf_5fe10d](../../navigation/functional_block/connector/castellated/adafruit/adaf_5fe10d/README.md) | [JP1 HEADER-1X7_CASTEL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) (candidate) |
| [B9 · I/O B](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fe10d&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [castellated](../../navigation/functional_block/connector/castellated/README.md) / [adafruit](../../navigation/functional_block/connector/castellated/adafruit/README.md) / [adaf_5fe10d_b9](../../navigation/functional_block/connector/castellated/adafruit/adaf_5fe10d_b9/README.md) | [JP3 HEADER-1X7_CASTEL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) (candidate) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fe10d&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [adafruit](../../navigation/functional_block/programming/reset/adafruit/README.md) / [adaf_5fe10d](../../navigation/functional_block/programming/reset/adafruit/adaf_5fe10d/README.md) | B1 BTN_RST (unmatched) · [C4 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) · [R1 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B3 · Boot](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fe10d&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [boot](../../navigation/functional_block/programming/boot/README.md) / [adafruit](../../navigation/functional_block/programming/boot/adafruit/README.md) / [adaf_5fe10d](../../navigation/functional_block/programming/boot/adafruit/adaf_5fe10d/README.md) | B2 BTN_BOOT (unmatched) · [R2 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Pixel](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fe10d&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [adafruit](../../navigation/functional_block/indicator/addressable_led/adafruit/README.md) / [adaf_5fe10d](../../navigation/functional_block/indicator/addressable_led/adafruit/adaf_5fe10d/README.md) | LED1 WS2812B_SK6805_1515 (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · GND](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fe10d&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_5fe10d](../../navigation/functional_block/test/contact/adafruit/adaf_5fe10d/README.md) | TP2 TESTPOINT_MINUS (unmatched) |
| [B13 · +5 V](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fe10d&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_5fe10d_b13](../../navigation/functional_block/test/contact/adafruit/adaf_5fe10d_b13/README.md) | TP1 TESTPOINT_PLUS13 (unmatched) |
| [B14 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fe10d&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_5fe10d_b14](../../navigation/functional_block/test/contact/adafruit/adaf_5fe10d_b14/README.md) | SWC1 TPB1,27 (unmatched) |
| [B15 · D+](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fe10d&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_5fe10d_b15](../../navigation/functional_block/test/contact/adafruit/adaf_5fe10d_b15/README.md) | SWC2 TPTP15R (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1 and JP3 duplicate MOSI/A2/P1.5. B1 pulls reset to 3.3V. B2 reaches D+ through R2 for boot. SWC1 and SWC2 reach reset and D+, respectively.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

15 blocks · 108 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
