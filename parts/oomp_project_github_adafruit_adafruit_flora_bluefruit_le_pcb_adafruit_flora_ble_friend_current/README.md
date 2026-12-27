# Adafruit Flora BLE Friend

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

OOMP matched **8 of 12 eligible references (66.7%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 33 other references. The PCB contains 26 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0805_blue`](https://oom.lt/electronic_led_0805_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R4 | 3 | [`electronic_resistor_0805_2000_ohm`](https://oom.lt/electronic_resistor_0805_2000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| DFU0 | KMR2 | BTN_KMR2_4.6X2.8 | Component family was inferred, but package size was not. |
| SW1 | EG1319 | EG1390 | No supported OOMP component family could be inferred. |
| U1 | MBT40 | BLE_MODULE_RAYTAC_MDBT40 | No supported OOMP component family could be inferred. |
| Y1 | 32.768kHz (535-9166-2-ND) | CRYSTAL_CYL_2X6MM_SMT | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Flora-Bluefruit-LE-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4e9a3) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_flora_bluefruit_le_pcb_adafruit_flora_ble_friend_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [radio](../../navigation/board_pattern/radio/README.md) / [bluetooth](../../navigation/board_pattern/radio/bluetooth/README.md) / [adafruit](../../navigation/board_pattern/radio/bluetooth/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Flora BLE Friend modules">](oomp_normalized/presentation/module_square.svg)

[Configuration](#configuration-blocks) | [Programming](#programming-blocks) | [Connector](#connector-blocks) | [Indicator](#indicator-blocks) | [Clock](#clock-blocks) | [Communication](#communication-blocks) | [Power supply](#power-supply-blocks) | [Test](#test-blocks)

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Mode selection](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4e9a3&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [mode](../../navigation/functional_block/configuration/mode/README.md) / [adafruit](../../navigation/functional_block/configuration/mode/adafruit/README.md) / [adaf_d4e9a3](../../navigation/functional_block/configuration/mode/adafruit/adaf_d4e9a3/README.md) | SW1 EG1319 (unmatched) · [R4 2K](https://oom.lt/electronic_resistor_0805_2000_ohm) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · DFU switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4e9a3&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [boot](../../navigation/functional_block/programming/boot/README.md) / [adafruit](../../navigation/functional_block/programming/boot/adafruit/README.md) / [adaf_d4e9a3](../../navigation/functional_block/programming/boot/adafruit/adaf_d4e9a3/README.md) | DFU0 KMR2 (unmatched) · [R3 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Sew tabs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4e9a3&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [sew_tab](../../navigation/functional_block/connector/sew_tab/README.md) / [adafruit](../../navigation/functional_block/connector/sew_tab/adafruit/README.md) / [adaf_d4e9a3](../../navigation/functional_block/connector/sew_tab/adafruit/adaf_d4e9a3/README.md) | GND0 SEWTAP-2.0IN (unmatched) · RX0 SEWTAP-2.0IN (unmatched) · TP1 SEWTAP-2.0IN (unmatched) · TX0 SEWTAP-2.0IN (unmatched) · UNK3V3IN0 SEWTAP-2.0IN (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4e9a3&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_d4e9a3](../../navigation/functional_block/indicator/activity/adafruit/adaf_d4e9a3/README.md) | [D2 BLUE](https://oom.lt/electronic_led_0805_blue) · [R2 2K](https://oom.lt/electronic_resistor_0805_2000_ohm) |
| [B5 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4e9a3&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_d4e9a3_b5](../../navigation/functional_block/indicator/activity/adafruit/adaf_d4e9a3_b5/README.md) | [D1 RED](https://oom.lt/electronic_led_0805_red) · [R1 2K](https://oom.lt/electronic_resistor_0805_2000_ohm) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Crystal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4e9a3&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [adafruit](../../navigation/functional_block/clock/crystal/adafruit/README.md) / [adaf_d4e9a3](../../navigation/functional_block/clock/crystal/adafruit/adaf_d4e9a3/README.md) | Y1 32.768kHz (535-9166-2-ND) (unmatched) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Bluetooth](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4e9a3&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [bluetooth](../../navigation/functional_block/communication/radio/bluetooth/README.md) / [adafruit](../../navigation/functional_block/communication/radio/bluetooth/adafruit/README.md) / [adaf_d4e9a3](../../navigation/functional_block/communication/radio/bluetooth/adafruit/adaf_d4e9a3/README.md) | U1 MBT40 (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4e9a3&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_d4e9a3](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_d4e9a3/README.md) | [C1 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |
| [B9 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4e9a3&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_d4e9a3_b9](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_d4e9a3_b9/README.md) | [C2 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4e9a3&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_d4e9a3](../../navigation/functional_block/test/contact/adafruit/adaf_d4e9a3/README.md) | TP5 FCTRST (unmatched) |
| [B11 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4e9a3&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_d4e9a3_b11](../../navigation/functional_block/test/contact/adafruit/adaf_d4e9a3_b11/README.md) | TP2 SWCLK (unmatched) |
| [B12 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4e9a3&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_d4e9a3_b12](../../navigation/functional_block/test/contact/adafruit/adaf_d4e9a3_b12/README.md) | TP3 SWDIO (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

RXI and TXO reach U1 P0.11 and P0.09. Y1 spans XL1 and XL2. Implicit power pins DCC and DEC2 are singletons on pads 15 and 41.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

12 blocks · 78 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Verify SW1 value EG1319 against the EG1390 footprint and U1 MBT40 against the MDBT40 package.
<!-- catalogue-blocks:end -->
