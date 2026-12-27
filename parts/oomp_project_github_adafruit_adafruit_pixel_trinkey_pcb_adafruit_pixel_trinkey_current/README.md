# Adafruit Pixel Trinkey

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

OOMP matched **10 of 16 eligible references (62.5%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 48 other references. The PCB contains 40 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C3, C8 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C5 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0402_100_ohm`](https://oom.lt/electronic_resistor_0402_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4 | 2 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U1 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CN1 | USB_A-UGO4DD | USB_A-UGO4DD | Component family was inferred, but package size was not. |
| IC2 | 74HCT2G34 | SC70-6L | No supported OOMP component family could be inferred. |
| IC3 | ATSAMD21E | QFN32_5MM | No supported OOMP component family could be inferred. |
| LED1 | WS2812B_SK6805_1515 | SK6805_1515 | Component family was inferred, but package size was not. |
| RESET0 | RKB | BTN_RKB2_4.6X2.8 | PCB pad count or mounting type conflicts with the inferred part. |
| X1 | JST_SH_V | JST_SH3_RA | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Pixel-Trinkey-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=400ede) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_pixel_trinkey_pcb_adafruit_pixel_trinkey_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [lighting](../../navigation/board_pattern/lighting/README.md) / [usb](../../navigation/board_pattern/lighting/usb/README.md) / [adafruit](../../navigation/board_pattern/lighting/usb/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Pixel Trinkey modules">](oomp_normalized/presentation/module_square.svg)

[Level translation](#level-translation-blocks) | [Power supply](#power-supply-blocks) | [Controller](#controller-blocks) | [Connector](#connector-blocks) | [Indicator](#indicator-blocks) | [Programming](#programming-blocks) | [Test](#test-blocks)

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · 74hct2g34](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=400ede&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [74hct2g34](../../navigation/functional_block/level_translation/integrated/74hct2g34/README.md) / [adafruit](../../navigation/functional_block/level_translation/integrated/74hct2g34/adafruit/README.md) / [adaf_400ede_b1](../../navigation/functional_block/level_translation/integrated/74hct2g34/adafruit/adaf_400ede_b1/README.md) | IC2 74HCT2G34 (unmatched) · [R1 100](https://oom.lt/electronic_resistor_0402_100_ohm) · [R2 100](https://oom.lt/electronic_resistor_0402_100_ohm) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Voltage sense](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=400ede&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [voltage_sense](../../navigation/functional_block/power_supply/voltage_sense/README.md) / [adafruit](../../navigation/functional_block/power_supply/voltage_sense/adafruit/README.md) / [adaf_400ede_b2](../../navigation/functional_block/power_supply/voltage_sense/adafruit/adaf_400ede_b2/README.md) | [R3 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) · [R4 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B4 · Ap2127](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=400ede&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2127](../../navigation/functional_block/power_supply/linear_regulator/ap2127/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/ap2127/adafruit/README.md) / [adaf_400ede](../../navigation/functional_block/power_supply/linear_regulator/ap2127/adafruit/adaf_400ede/README.md) | [U1 AP2127K-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1) · [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C8 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Atsamd21e](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=400ede&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atsamd21e](../../navigation/functional_block/controller/microcontroller/atsamd21e/README.md) / [adafruit](../../navigation/functional_block/controller/microcontroller/atsamd21e/adafruit/README.md) / [adaf_400ede_b3](../../navigation/functional_block/controller/microcontroller/atsamd21e/adafruit/adaf_400ede_b3/README.md) | IC3 ATSAMD21E (unmatched) · [C4 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C5 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=400ede&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [adafruit](../../navigation/functional_block/connector/contact/adafruit/README.md) / [adaf_400ede_b5](../../navigation/functional_block/connector/contact/adafruit/adaf_400ede_b5/README.md) | X1 JST_SH_V (unmatched) |
| [B6 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=400ede&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [adafruit](../../navigation/functional_block/connector/terminal/adafruit/README.md) / [adaf_400ede_b6](../../navigation/functional_block/connector/terminal/adafruit/adaf_400ede_b6/README.md) | [JP1 4p 2.54mm TERM](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) (candidate) |
| [B7 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=400ede&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [adafruit](../../navigation/functional_block/connector/usb/adafruit/README.md) / [adaf_400ede](../../navigation/functional_block/connector/usb/adafruit/adaf_400ede/README.md) | CN1 USB_A-UGO4DD (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Addressable led](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=400ede&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [adafruit](../../navigation/functional_block/indicator/addressable_led/adafruit/README.md) / [adaf_400ede](../../navigation/functional_block/indicator/addressable_led/adafruit/adaf_400ede/README.md) | LED1 WS2812B_SK6805_1515 (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=400ede&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [adafruit](../../navigation/functional_block/programming/reset/adafruit/README.md) / [adaf_400ede](../../navigation/functional_block/programming/reset/adafruit/adaf_400ede/README.md) | RESET0 RKB (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=400ede&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_400ede](../../navigation/functional_block/test/contact/adafruit/adaf_400ede/README.md) | SWC0 TPTP15R (unmatched) |
| [B11 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=400ede&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_400ede_b11](../../navigation/functional_block/test/contact/adafruit/adaf_400ede_b11/README.md) | RST0 TPTP16R (unmatched) |
| [B12 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=400ede&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_400ede_b12](../../navigation/functional_block/test/contact/adafruit/adaf_400ede_b12/README.md) | SWD0 TPTP16R (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1 carries CLK_5V and DAT_5V via 100 ohm branches from IC2. A0 taps VBUS through R3 and R4. X1 accesses PA06 independently of SWD.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

12 blocks · 84 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Verify IC2 74HCT2G34 against the 74LVC2G34 symbol before relying on logic compatibility.
<!-- catalogue-blocks:end -->
