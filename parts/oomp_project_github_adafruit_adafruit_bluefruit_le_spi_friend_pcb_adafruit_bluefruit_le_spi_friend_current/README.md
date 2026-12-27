# Adafruit Bluefruit LE SPI Friend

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

OOMP matched **15 of 20 eligible references (75.0%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 31 other references. The PCB contains 29 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0805_blue`](https://oom.lt/electronic_led_0805_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3 | 1 | [`electronic_diode_switching_sod_323_onsemi_1n4148ws`](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_9_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q1 | 1 | [`electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138`](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0805_2000_ohm`](https://oom.lt/electronic_resistor_0805_2000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4, R5 | 3 | [`electronic_resistor_0805_100000_ohm`](https://oom.lt/electronic_resistor_0805_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$28, U$29 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC1 | 74LVC2G34DBVR | SOT23-6 | No supported OOMP component family could be inferred. |
| U1 | 32KB NRF51822 | BLE_MODULE_RAYTAC_MDBT40 | No supported OOMP component family could be inferred. |
| U2 | MIC5225-3.3 | SOT23-5 | No supported OOMP component family could be inferred. |
| VTREF0 | THREEV | PAD-1.5X2.0 | No supported OOMP component family could be inferred. |
| Y1 | 32.768kHz (535-9166-2-ND) | CRYSTAL_CYL_2X6MM_SMT | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Bluefruit-LE-SPI-Friend-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0379f) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_bluefruit_le_spi_friend_pcb_adafruit_bluefruit_le_spi_friend_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [radio](../../navigation/board_pattern/radio/README.md) / [spi](../../navigation/board_pattern/radio/spi/README.md) / [adafruit](../../navigation/board_pattern/radio/spi/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Bluefruit LE SPI Friend modules">](oomp_normalized/presentation/module_square.svg)

[Level translation](#level-translation-blocks) | [Indicator](#indicator-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Clock](#clock-blocks) | [Communication](#communication-blocks) | [Connector](#connector-blocks) | [Test](#test-blocks)

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reset translation](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0379f&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [bus_channel](../../navigation/functional_block/level_translation/bus_channel/README.md) / [adafruit](../../navigation/functional_block/level_translation/bus_channel/adafruit/README.md) / [adaf_c0379f](../../navigation/functional_block/level_translation/bus_channel/adafruit/adaf_c0379f/README.md) | [Q1 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) · [R3 100K](https://oom.lt/electronic_resistor_0805_100000_ohm) · [R4 100K](https://oom.lt/electronic_resistor_0805_100000_ohm) |
| [B10 · 74lvc2g34](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0379f&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [74lvc2g34](../../navigation/functional_block/level_translation/integrated/74lvc2g34/README.md) / [adafruit](../../navigation/functional_block/level_translation/integrated/74lvc2g34/adafruit/README.md) / [adaf_c0379f](../../navigation/functional_block/level_translation/integrated/74lvc2g34/adafruit/adaf_c0379f/README.md) | IC1 74LVC2G34DBVR (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0379f&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_c0379f](../../navigation/functional_block/indicator/activity/adafruit/adaf_c0379f/README.md) | [D2 BLUE](https://oom.lt/electronic_led_0805_blue) · [R2 2K](https://oom.lt/electronic_resistor_0805_2000_ohm) |
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0379f&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_c0379f_b3](../../navigation/functional_block/indicator/activity/adafruit/adaf_c0379f_b3/README.md) | [D1 RED](https://oom.lt/electronic_led_0805_red) · [R1 2K](https://oom.lt/electronic_resistor_0805_2000_ohm) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · MIC5225-3.3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0379f&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5225](../../navigation/functional_block/power_supply/linear_regulator/mic5225/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/mic5225/adafruit/README.md) / [adaf_c0379f](../../navigation/functional_block/power_supply/linear_regulator/mic5225/adafruit/adaf_c0379f/README.md) | U2 MIC5225-3.3 (unmatched) · [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B11 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0379f&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_c0379f](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_c0379f/README.md) | [C4 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B12 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0379f&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_0ab7f0_b13](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_0ab7f0_b13/README.md) | [C1 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0379f&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [adafruit](../../navigation/functional_block/analog/diode/adafruit/README.md) / [adaf_e84a77](../../navigation/functional_block/analog/diode/adafruit/adaf_e84a77/README.md) | [D3 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |
| [B6 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0379f&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_c0379f](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_c0379f/README.md) | [R5 100K](https://oom.lt/electronic_resistor_0805_100000_ohm) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Crystal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0379f&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [adafruit](../../navigation/functional_block/clock/crystal/adafruit/README.md) / [adaf_c0379f](../../navigation/functional_block/clock/crystal/adafruit/adaf_c0379f/README.md) | Y1 32.768kHz (535-9166-2-ND) (unmatched) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Nrf51822](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0379f&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [nrf51822](../../navigation/functional_block/communication/radio/nrf51822/README.md) / [adafruit](../../navigation/functional_block/communication/radio/nrf51822/adafruit/README.md) / [adaf_c0379f](../../navigation/functional_block/communication/radio/nrf51822/adafruit/adaf_c0379f/README.md) | U1 32KB NRF51822 (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · SPI and control](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0379f&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_c0379f](../../navigation/functional_block/connector/header/adafruit/adaf_c0379f/README.md) | [JP2 HEADER-1X970MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0379f&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_c0379f](../../navigation/functional_block/test/contact/adafruit/adaf_c0379f/README.md) | TP3 FCTRST (unmatched) |
| [B14 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0379f&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_27a5af_b18](../../navigation/functional_block/test/contact/adafruit/adaf_27a5af_b18/README.md) | TP1 SWCLK (unmatched) |
| [B15 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0379f&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_27a5af_b19](../../navigation/functional_block/test/contact/adafruit/adaf_27a5af_b19/README.md) | TP2 SWDIO (unmatched) |
| [B16 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0379f&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_c0379f_b16](../../navigation/functional_block/test/contact/adafruit/adaf_c0379f_b16/README.md) | VTREF0 THREEV (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

IC1 buffers MOSI and SCK. D3 couples select while Q1 translates SWDIO/RST. Check DFU and IRQ separately.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

16 blocks · 93 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B9) | SPI and control | SCK and MOSI reach IC1. MISO and IRQ return directly. SWDIO/RST crosses Q1. |
<!-- catalogue-blocks:end -->
