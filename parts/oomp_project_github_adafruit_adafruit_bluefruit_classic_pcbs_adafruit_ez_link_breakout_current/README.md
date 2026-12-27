# Adafruit EZ-Link Breakout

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

OOMP matched **14 of 21 eligible references (66.7%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 38 other references. The PCB contains 32 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C4 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED3, LED4 | 2 | [`electronic_led_0805_blue`](https://oom.lt/electronic_led_0805_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R6 | 2 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0805_470_ohm`](https://oom.lt/electronic_resistor_0805_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0805_2200_ohm`](https://oom.lt/electronic_resistor_0805_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8, R10 | 2 | [`electronic_resistor_0805_220_ohm`](https://oom.lt/electronic_resistor_0805_220_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D2 | MBR120 | SOD-123 | Component family was inferred, but package size was not. |
| IC1 | 74LVC2G34DBVR | SOT23-6 | No supported OOMP component family could be inferred. |
| JP5 | HEADER-2X3 | 2X03_ROUND_70MIL | Component family was inferred, but package size was not. |
| SW1 | SPST_TACT-KMR2 | KMR2 | No supported OOMP component family could be inferred. |
| U1 | BlueFruit | BLUETOOTH_MODULE | No supported OOMP component family could be inferred. |
| U2 | MIC5225-3.3 | SOT23-5 | No supported OOMP component family could be inferred. |
| VBAT0 | JST-2PH | JST-PH-2-SMT-RA | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Bluefruit-Classic-PCBs)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d68dc2) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_bluefruit_classic_pcbs_adafruit_ez_link_breakout_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [bluetooth](../../navigation/board_pattern/interface/bluetooth/README.md) / [adafruit](../../navigation/board_pattern/interface/bluetooth/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit EZ Link Breakout modules">](oomp_normalized/presentation/module_square.svg)

[Indicator](#indicator-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Communication](#communication-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks) | [Level translation](#level-translation-blocks) | [Programming](#programming-blocks)

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d68dc2&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_d68dc2](../../navigation/functional_block/indicator/activity/adafruit/adaf_d68dc2/README.md) | [LED3 Blue](https://oom.lt/electronic_led_0805_blue) · [R8 220](https://oom.lt/electronic_resistor_0805_220_ohm) |
| [B2 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d68dc2&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_d68dc2_b2](../../navigation/functional_block/indicator/activity/adafruit/adaf_d68dc2_b2/README.md) | [LED4 Blue](https://oom.lt/electronic_led_0805_blue) · [R10 220](https://oom.lt/electronic_resistor_0805_220_ohm) |
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d68dc2&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_d68dc2_b3](../../navigation/functional_block/indicator/activity/adafruit/adaf_d68dc2_b3/README.md) | [LED1 RED](https://oom.lt/electronic_led_0805_red) · [R2 470](https://oom.lt/electronic_resistor_0805_470_ohm) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · MIC5225-3.3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d68dc2&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5225](../../navigation/functional_block/power_supply/linear_regulator/mic5225/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/mic5225/adafruit/README.md) / [adaf_d68dc2](../../navigation/functional_block/power_supply/linear_regulator/mic5225/adafruit/adaf_d68dc2/README.md) | U2 MIC5225-3.3 (unmatched) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C4 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B16 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d68dc2&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [diode](../../navigation/functional_block/power_supply/diode/README.md) / [adafruit](../../navigation/functional_block/power_supply/diode/adafruit/README.md) / [adaf_d68dc2](../../navigation/functional_block/power_supply/diode/adafruit/adaf_d68dc2/README.md) | [D2 MBR120](https://oom.lt/electronic_diode_schottky_sod_123) (candidate) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d68dc2&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_d68dc2](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_d68dc2/README.md) | [R6 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B6 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d68dc2&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_d68dc2](../../navigation/functional_block/analog/resistor/adafruit/adaf_d68dc2/README.md) | [R5 2.2K](https://oom.lt/electronic_resistor_0805_2200_ohm) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Bluetooth](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d68dc2&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [bluetooth](../../navigation/functional_block/communication/radio/bluetooth/README.md) / [adafruit](../../navigation/functional_block/communication/radio/bluetooth/adafruit/README.md) / [adaf_d68dc2](../../navigation/functional_block/communication/radio/bluetooth/adafruit/adaf_d68dc2/README.md) | U1 BlueFruit (unmatched) |
| [B8 · Selector](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d68dc2&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [uart](../../navigation/functional_block/communication/uart/README.md) / [selector](../../navigation/functional_block/communication/uart/selector/README.md) / [adafruit](../../navigation/functional_block/communication/uart/selector/adafruit/README.md) / [adaf_d68dc2](../../navigation/functional_block/communication/uart/selector/adafruit/adaf_d68dc2/README.md) | SJ1 SOLDERJUMPER_2WAY (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Battery](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d68dc2&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [adafruit](../../navigation/functional_block/connector/battery/adafruit/README.md) / [adaf_d68dc2](../../navigation/functional_block/connector/battery/adafruit/adaf_d68dc2/README.md) | VBAT0 JST-2PH (unmatched) |
| [B10 · Module SPI](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d68dc2&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_d68dc2](../../navigation/functional_block/connector/header/adafruit/adaf_d68dc2/README.md) | JP5 HEADER-2X3 (unmatched) |
| [B11 · +3V3 taps](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d68dc2&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_d68dc2_b11](../../navigation/functional_block/connector/header/adafruit/adaf_d68dc2_b11/README.md) | [JP1 PINHD-1X1CB](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B12 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d68dc2&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_d68dc2_b12](../../navigation/functional_block/connector/header/adafruit/adaf_d68dc2_b12/README.md) | [JP2 PINHD-1X1CB](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B13 · UART and flow](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d68dc2&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_d68dc2_b13](../../navigation/functional_block/connector/header/adafruit/adaf_d68dc2_b13/README.md) | [JP4 PINHD-1X6B](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d68dc2&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_d68dc2](../../navigation/functional_block/input/switch/adafruit/adaf_d68dc2/README.md) | SW1 SPST_TACT-KMR2 (unmatched) |

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B15 · 74lvc2g34](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d68dc2&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [74lvc2g34](../../navigation/functional_block/level_translation/integrated/74lvc2g34/README.md) / [adafruit](../../navigation/functional_block/level_translation/integrated/74lvc2g34/adafruit/README.md) / [adaf_d68dc2](../../navigation/functional_block/level_translation/integrated/74lvc2g34/adafruit/adaf_d68dc2/README.md) | IC1 74LVC2G34DBVR (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d68dc2&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [adafruit](../../navigation/functional_block/programming/reset_bias/adafruit/README.md) / [adaf_d68dc2](../../navigation/functional_block/programming/reset_bias/adafruit/adaf_d68dc2/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

SJ1 selects RTS or DTR. IC1 buffers RXD and DSR. TXD stays direct. VBAT0 names the JST connector.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

17 blocks · 92 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP5](oomp_normalized/presentation/functional_blocks.html#B10) | Module SPI | CLK, MISO, MOSI and CS reach U1 with VBAT and ground. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B11) | +3V3 taps | All assigned contacts share +3V3. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B12) | Status | STATE reaches the BlueFruit module directly. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B13) | UART and flow | RXD_5V and DSR_5V reach IC1. TXD reaches U1. Check SJ1 for RTS or DTR. |
<!-- catalogue-blocks:end -->
