# Adafruit Prop Maker FeatherWing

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

OOMP matched **22 of 40 eligible references (55.0%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 50 other references. The PCB contains 48 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C15 | 4 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C9, C13 | 3 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| EN_PINS0, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| IC4 | 1 | [`electronic_sensor_accelerometer_lga_16_st_lis3dhtr`](https://oom.lt/electronic_sensor_accelerometer_lga_16_st_lis3dhtr) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_16_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R4, R5, R6, R11 | 5 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R12, R13 | 2 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | MBR120 | SOD-123 | Component family was inferred, but package size was not. |
| D2 | MBR120 | SOD-123 | Component family was inferred, but package size was not. |
| IC2 | 74AHCT1G125DBV | SOT23-5 | No supported OOMP component family could be inferred. |
| MS1 | FEATHERWING | FEATHERWING | No supported OOMP component family could be inferred. |
| NEO0 | JST PH 3 | JSTPH3 | No supported OOMP component family could be inferred. |
| Q2 | DMG3406 | SOT23-WIDE | Component family was inferred, but package size was not. |
| Q3 | DMG3415U-7 | SOT23-WIDE | Component family was inferred, but package size was not. |
| Q4 | DMG3406 | SOT23-WIDE | Component family was inferred, but package size was not. |
| Q5 | DMG3406 | SOT23-WIDE | Component family was inferred, but package size was not. |
| Q6 | DMG3406 | SOT23-WIDE | Component family was inferred, but package size was not. |
| R7 | 3o | _1206 | The component value could not be normalized into an OOMP ID. |
| R8 | 1.75o | _1206 | The component value could not be normalized into an OOMP ID. |
| R9 | 1.75o | _1206 | The component value could not be normalized into an OOMP ID. |
| SW1 | KMR2 | BTN_KMR2_4.6X2.8 | No supported OOMP component family could be inferred. |
| U5 | PAM8302AASCR | MSOP8_0.65MM | No supported OOMP component family could be inferred. |
| U$1 | CON_MOLEX_2P | 53398-0271 | No supported OOMP component family could be inferred. |
| VR2 | 10K trim | TRIMPOT_BOURNS_3303W | No supported OOMP component family could be inferred. |
| X6 | CON_JST_PH_2PIN_MTPH2 | JSTPH2 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Prop-Maker-FeatherWing-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_prop_maker_feather_wing_pcb_adafruit_prop_maker_feather_wing_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mixed_shield](../../navigation/board_pattern/mixed_shield/README.md) / [adafruit](../../navigation/board_pattern/mixed_shield/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Prop Maker Feather Wing modules">](oomp_normalized/presentation/module_square.svg)

[Power supply](#power-supply-blocks) | [Drive](#drive-blocks) | [Communication](#communication-blocks) | [Sensor](#sensor-blocks) | [Analog](#analog-blocks) | [Audio](#audio-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks) | [Logic](#logic-blocks)

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Peripheral power](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [load_switch](../../navigation/functional_block/power_supply/load_switch/README.md) / [adafruit](../../navigation/functional_block/power_supply/load_switch/adafruit/README.md) / [adaf_80fea2](../../navigation/functional_block/power_supply/load_switch/adafruit/adaf_80fea2/README.md) | Q3 DMG3415U-7 (unmatched) · Q2 DMG3406 (unmatched) · [D1 MBR120](https://oom.lt/electronic_diode_schottky_sod_123) (candidate) · [D2 MBR120](https://oom.lt/electronic_diode_schottky_sod_123) (candidate) · [R1 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · [R11 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) |

### Drive blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · RGB branch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [low_side_mosfet](../../navigation/functional_block/drive/low_side_mosfet/README.md) / [adafruit](../../navigation/functional_block/drive/low_side_mosfet/adafruit/README.md) / [adaf_80fea2](../../navigation/functional_block/drive/low_side_mosfet/adafruit/adaf_80fea2/README.md) | Q4 DMG3406 (unmatched) · [R4 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · R9 1.75o (unmatched) |
| [B3 · RGB branch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [low_side_mosfet](../../navigation/functional_block/drive/low_side_mosfet/README.md) / [adafruit](../../navigation/functional_block/drive/low_side_mosfet/adafruit/README.md) / [adaf_80fea2_b3](../../navigation/functional_block/drive/low_side_mosfet/adafruit/adaf_80fea2_b3/README.md) | Q5 DMG3406 (unmatched) · [R5 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · R8 1.75o (unmatched) |
| [B4 · RGB branch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [low_side_mosfet](../../navigation/functional_block/drive/low_side_mosfet/README.md) / [adafruit](../../navigation/functional_block/drive/low_side_mosfet/adafruit/README.md) / [adaf_80fea2_b4](../../navigation/functional_block/drive/low_side_mosfet/adafruit/adaf_80fea2_b4/README.md) | Q6 DMG3406 (unmatched) · [R6 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · R7 3o (unmatched) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [adafruit](../../navigation/functional_block/communication/i2c/pullups/adafruit/README.md) / [adaf_80fea2](../../navigation/functional_block/communication/i2c/pullups/adafruit/adaf_80fea2/README.md) | [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R3 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · LIS3DH](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [motion](../../navigation/functional_block/sensor/motion/README.md) / [lis3dh](../../navigation/functional_block/sensor/motion/lis3dh/README.md) / [adafruit](../../navigation/functional_block/sensor/motion/lis3dh/adafruit/README.md) / [adaf_80fea2](../../navigation/functional_block/sensor/motion/lis3dh/adafruit/adaf_80fea2/README.md) | [IC4 LIS3DH](https://oom.lt/electronic_sensor_accelerometer_lga_16_st_lis3dhtr) · [C4 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_80fea2](../../navigation/functional_block/analog/capacitor/adafruit/adaf_80fea2/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B8 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_80fea2](../../navigation/functional_block/analog/capacitor/adafruit/adaf_80fea2/README.md) | [C15 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B9 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_80fea2](../../navigation/functional_block/analog/capacitor/adafruit/adaf_80fea2/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B10 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_80fea2](../../navigation/functional_block/analog/capacitor/adafruit/adaf_80fea2/README.md) | [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B11 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_80fea2_b11](../../navigation/functional_block/analog/capacitor/adafruit/adaf_80fea2_b11/README.md) | [C13 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B12 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_80fea2_b12](../../navigation/functional_block/analog/capacitor/adafruit/adaf_80fea2_b12/README.md) | [C9 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B13 · Potentiometer](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [potentiometer](../../navigation/functional_block/analog/potentiometer/README.md) / [adafruit](../../navigation/functional_block/analog/potentiometer/adafruit/README.md) / [adaf_80fea2](../../navigation/functional_block/analog/potentiometer/adafruit/adaf_80fea2/README.md) | VR2 10K trim (unmatched) |
| [B14 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_80fea2](../../navigation/functional_block/analog/resistor/adafruit/adaf_80fea2/README.md) | [R12 100](https://oom.lt/electronic_resistor_0603_100_ohm) |
| [B15 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_80fea2_b15](../../navigation/functional_block/analog/resistor/adafruit/adaf_80fea2_b15/README.md) | [R13 100](https://oom.lt/electronic_resistor_0603_100_ohm) |

### Audio blocks

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Amplifier](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [amplifier](../../navigation/functional_block/audio/amplifier/README.md) / [adafruit](../../navigation/functional_block/audio/amplifier/adafruit/README.md) / [adaf_80fea2](../../navigation/functional_block/audio/amplifier/adafruit/adaf_80fea2/README.md) | U5 PAM8302AASCR (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Audio](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [audio](../../navigation/functional_block/connector/audio/README.md) / [adafruit](../../navigation/functional_block/connector/audio/adafruit/README.md) / [adaf_b2ad74](../../navigation/functional_block/connector/audio/adafruit/adaf_b2ad74/README.md) | U$1 CON_MOLEX_2P (unmatched) |
| [B18 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [adafruit](../../navigation/functional_block/connector/contact/adafruit/README.md) / [adaf_80fea2](../../navigation/functional_block/connector/contact/adafruit/adaf_80fea2/README.md) | X6 CON_JST_PH_2PIN_MTPH2 (unmatched) |
| [B19 · Feather](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [feather](../../navigation/functional_block/connector/feather/README.md) / [adafruit](../../navigation/functional_block/connector/feather/adafruit/README.md) / [adaf_80fea2](../../navigation/functional_block/connector/feather/adafruit/adaf_80fea2/README.md) | MS1 FEATHERWING (unmatched) |
| [B20 · Prop controls](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_80fea2](../../navigation/functional_block/connector/header/adafruit/adaf_80fea2/README.md) | [JP1 HEADER-1X12](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |
| [B21 · Audio and host I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_80fea2_b21](../../navigation/functional_block/connector/header/adafruit/adaf_80fea2_b21/README.md) | [JP4 HEADER-1X16ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) |
| [B22 · Control contacts](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_80fea2_b22](../../navigation/functional_block/connector/header/adafruit/adaf_80fea2_b22/README.md) | [EN_PINS0 HEADER-1X2ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B23 · Switch contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_80fea2_b23](../../navigation/functional_block/connector/header/adafruit/adaf_80fea2_b23/README.md) | [JP2 HEADER-1X2ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B24 · RGB output](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_80fea2_b24](../../navigation/functional_block/connector/header/adafruit/adaf_80fea2_b24/README.md) | [JP5 HEADER-1X4ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B25 · Jst](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [adafruit](../../navigation/functional_block/connector/jst/adafruit/README.md) / [adaf_80fea2](../../navigation/functional_block/connector/jst/adafruit/adaf_80fea2/README.md) | NEO0 JST PH 3 (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B26 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_80fea2](../../navigation/functional_block/input/switch/adafruit/adaf_80fea2/README.md) | SW1 KMR2 (unmatched) |

### Logic blocks

| Circuit and taxonomy | Components |
|---|---|
| [B27 · Buffer](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [buffer](../../navigation/functional_block/logic/buffer/README.md) / [adafruit](../../navigation/functional_block/logic/buffer/adafruit/README.md) / [adaf_80fea2](../../navigation/functional_block/logic/buffer/adafruit/adaf_80fea2/README.md) | IC2 74AHCT1G125DBV (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Q3 switches V+ from the diode-fed VBUS and VBAT node. A0 feeds the audio control. IC2 buffers the pixel branch.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

27 blocks · 168 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [MS1](oomp_normalized/presentation/functional_blocks.html#B19) | Feather sensor and lighting I/O | SCL and SDA accompany IRQ, SWITCH, NEOPIXEL and separate red, green and blue signals. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B20) | Prop controls | SCL/SDA and IRQ serve the accelerometer. RGB, NEOPIXEL and POWER reach switched branches. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B21) | Audio and host I/O | A0 feeds VR2. SPI and RX/TX contacts pass through from MS1. |
| [EN_PINS0](oomp_normalized/presentation/functional_blocks.html#B22) | Control contacts | ENABLE and ground reach the power switch. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B23) | Switch contact | SWITCH and ground reach the host input. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B24) | RGB output | V+ and three switched resistor branches reach the four contacts. |
<!-- catalogue-blocks:end -->
