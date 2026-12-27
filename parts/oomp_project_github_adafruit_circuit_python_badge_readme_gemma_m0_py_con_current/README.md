# final_versions/PYCON_2018/Gemma M0 rev D PyCon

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

OOMP matched **7 of 15 eligible references (46.7%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 33 other references. The PCB contains 29 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C8 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| PWR0 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U1 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CN1 | JST-PH | JSTPH2 | Component family was inferred, but package size was not. |
| D1 | SCHOTTKY | SOD-123FL | Component family was inferred, but package size was not. |
| D2 | SCHOTTKY | SOD-123FL | Component family was inferred, but package size was not. |
| IC1 | ATSAMD21E | QFN32_5MM | No supported OOMP component family could be inferred. |
| LED1 | AP102-2020 | APA102_2020 | Component family was inferred, but package size was not. |
| Q1 | reset | BTN_KMR2_4.6X2.8 | Component family was inferred, but package size was not. |
| SW1 | EG1218 | EG1390 | No supported OOMP component family could be inferred. |
| X2 | MicroUSB | 4UCONN_20329_V2 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/CircuitPython_Badge_README)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab3b8c) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_circuit_python_badge_readme_gemma_m0_py_con_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [wearable](../../navigation/board_pattern/mcu_breakout/wearable/README.md) / [adafruit](../../navigation/board_pattern/mcu_breakout/wearable/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Gemma M0 Py Con modules">](oomp_normalized/presentation/module_square.svg)

[Power supply](#power-supply-blocks) | [Connector](#connector-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Programming](#programming-blocks) | [Test](#test-blocks)

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Battery or USB](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab3b8c&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [diode_or](../../navigation/functional_block/power_supply/diode_or/README.md) / [adafruit](../../navigation/functional_block/power_supply/diode_or/adafruit/README.md) / [adaf_e47843](../../navigation/functional_block/power_supply/diode_or/adafruit/adaf_e47843/README.md) | [D1 SCHOTTKY](https://oom.lt/electronic_diode_schottky_sod_123) (candidate) · [D2 SCHOTTKY](https://oom.lt/electronic_diode_schottky_sod_123) (candidate) |
| [B5 · AP2112K-3.3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab3b8c&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/adafruit/README.md) / [adaf_e47843](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/adafruit/adaf_e47843/README.md) | [U1 AP2112K-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C8 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C2 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B9 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab3b8c&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_e47843](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_e47843/README.md) | [C3 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B10 · Input switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab3b8c&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [input_switch](../../navigation/functional_block/power_supply/input_switch/README.md) / [adafruit](../../navigation/functional_block/power_supply/input_switch/adafruit/README.md) / [adaf_e47843](../../navigation/functional_block/power_supply/input_switch/adafruit/adaf_e47843/README.md) | SW1 EG1218 (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Sew tabs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab3b8c&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [sew_tab](../../navigation/functional_block/connector/sew_tab/README.md) / [adafruit](../../navigation/functional_block/connector/sew_tab/adafruit/README.md) / [adaf_e47843](../../navigation/functional_block/connector/sew_tab/adafruit/adaf_e47843/README.md) | B0 SEWTAP-ALLIGATOR (unmatched) · B1 SEWTAP-ALLIGATOR (unmatched) · B2 SEWTAP-ALLIGATOR (unmatched) · GND0 SEWTAP-ALLIGATOR (unmatched) · UNK3V3 SEWTAP-ALLIGATOR (unmatched) · VBAT0 SEWTAP-ALLIGATOR (unmatched) |
| [B6 · Battery](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab3b8c&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [adafruit](../../navigation/functional_block/connector/battery/adafruit/README.md) / [adaf_e47843](../../navigation/functional_block/connector/battery/adafruit/adaf_e47843/README.md) | CN1 JST-PH (unmatched) |
| [B7 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab3b8c&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [adafruit](../../navigation/functional_block/connector/usb/adafruit/README.md) / [adaf_e47843](../../navigation/functional_block/connector/usb/adafruit/adaf_e47843/README.md) | X2 MicroUSB (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab3b8c&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_e47843](../../navigation/functional_block/indicator/activity/adafruit/adaf_e47843/README.md) | [PWR0 red](https://oom.lt/electronic_led_0603_red) · [R5 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B8 · Addressable led](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab3b8c&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [adafruit](../../navigation/functional_block/indicator/addressable_led/adafruit/README.md) / [adaf_e47843](../../navigation/functional_block/indicator/addressable_led/adafruit/adaf_e47843/README.md) | LED1 AP102-2020 (unmatched) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · ATSAMD21E](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab3b8c&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atsamd21e](../../navigation/functional_block/controller/microcontroller/atsamd21e/README.md) / [adafruit](../../navigation/functional_block/controller/microcontroller/atsamd21e/adafruit/README.md) / [adaf_e47843](../../navigation/functional_block/controller/microcontroller/atsamd21e/adafruit/adaf_e47843/README.md) | IC1 ATSAMD21E (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab3b8c&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [adafruit](../../navigation/functional_block/programming/reset/adafruit/README.md) / [adaf_94dc81](../../navigation/functional_block/programming/reset/adafruit/adaf_94dc81/README.md) | Q1 reset (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab3b8c&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_94dc81](../../navigation/functional_block/test/contact/adafruit/adaf_94dc81/README.md) | SWC0 TPTP15R (unmatched) |
| [B13 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab3b8c&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_e56f1b_b12](../../navigation/functional_block/test/contact/adafruit/adaf_e56f1b_b12/README.md) | SWD0 TPTP15R (unmatched) |
| [B14 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab3b8c&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_94dc81_b8](../../navigation/functional_block/test/contact/adafruit/adaf_94dc81_b8/README.md) | TP1 TPTP16R (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

B0 and B2 expose SDA/TX and SCL/RX. B1 exposes D1/A0. PWR0 is on D13. SWD pads and TP1 reset are separate. VBAT0 sees switched VOUT.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

14 blocks · 92 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
