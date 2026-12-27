# Adafruit NeoKey FeatherWing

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

OOMP matched **8 of 14 eligible references (57.1%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 25 other references. The PCB contains 22 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| CONN1 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP6 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_16_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| LED1 | WS2812B_SK6812E | NEO3535_REVERSE | Component family was inferred, but package size was not. |
| LED2 | WS2812B_SK6812E | NEO3535_REVERSE | Component family was inferred, but package size was not. |
| MS1 | FEATHERWING_NODIM | FEATHERWING_NODIM | No supported OOMP component family could be inferred. |
| SW1 | MX | KAILH_SOCKET | No supported OOMP component family could be inferred. |
| SW2 | MX | KAILH_SOCKET | No supported OOMP component family could be inferred. |
| SW3 | SWITCH_SPST_TACT_RA | SPST_TACTILE_RA | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-NeoKey-FeatherWing-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a7ed4) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_neo_key_feather_wing_pcb_adafruit_neo_key_feather_wing_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [input](../../navigation/board_pattern/input/README.md) / [shield](../../navigation/board_pattern/input/shield/README.md) / [keyboard](../../navigation/board_pattern/input/shield/keyboard/README.md) / [adafruit](../../navigation/board_pattern/input/shield/keyboard/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Neo Key Feather Wing modules">](oomp_normalized/presentation/module_square.svg)

[Input](#input-blocks) | [Connector](#connector-blocks) | [Configuration](#configuration-blocks) | [Indicator](#indicator-blocks) | [Power supply](#power-supply-blocks)

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Key input](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a7ed4&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_8a7ed4](../../navigation/functional_block/input/switch/adafruit/adaf_8a7ed4/README.md) | SW1 MX (unmatched) · [R1 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) · SJ1 SOLDERJUMPERCLOSED (unmatched) |
| [B2 · Key input](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a7ed4&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_8a7ed4_b2](../../navigation/functional_block/input/switch/adafruit/adaf_8a7ed4_b2/README.md) | SW2 MX (unmatched) · [R2 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) · SJ2 SOLDERJUMPERCLOSED (unmatched) |
| [B10 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a7ed4&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_8a7ed4_b10](../../navigation/functional_block/input/switch/adafruit/adaf_8a7ed4_b10/README.md) | SW3 SWITCH_SPST_TACT_RA (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · I2C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a7ed4&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [stemma_qt](../../navigation/functional_block/connector/i2c/stemma_qt/README.md) / [adafruit](../../navigation/functional_block/connector/i2c/stemma_qt/adafruit/README.md) / [adaf_8a7ed4](../../navigation/functional_block/connector/i2c/stemma_qt/adafruit/adaf_8a7ed4/README.md) | [CONN1 STEMMA_I2C_QT](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [JP5 HEADER-1X12](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |
| [B5 · Feather](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a7ed4&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [feather](../../navigation/functional_block/connector/feather/README.md) / [adafruit](../../navigation/functional_block/connector/feather/adafruit/README.md) / [adaf_8a7ed4](../../navigation/functional_block/connector/feather/adafruit/adaf_8a7ed4/README.md) | MS1 FEATHERWING_NODIM (unmatched) |
| [B6 · Feather signal row](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a7ed4&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_8a7ed4](../../navigation/functional_block/connector/header/adafruit/adaf_8a7ed4/README.md) | [JP6 HEADER-1X16ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) |
| [B7 · Keys and pixels](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a7ed4&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_8a7ed4_b7](../../navigation/functional_block/connector/header/adafruit/adaf_8a7ed4_b7/README.md) | [JP1 HEADER-1X4ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a7ed4&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_8a7ed4](../../navigation/functional_block/configuration/strap/adafruit/adaf_8a7ed4/README.md) | SJ3 SOLDERJUMPERCLOSED (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Addressable led](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a7ed4&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [adafruit](../../navigation/functional_block/indicator/addressable_led/adafruit/README.md) / [adaf_8a7ed4](../../navigation/functional_block/indicator/addressable_led/adafruit/adaf_8a7ed4/README.md) | LED1 WS2812B_SK6812E (unmatched) |
| [B9 · Addressable led](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a7ed4&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [adafruit](../../navigation/functional_block/indicator/addressable_led/adafruit/README.md) / [adaf_8a7ed4_b9](../../navigation/functional_block/indicator/addressable_led/adafruit/adaf_8a7ed4_b9/README.md) | LED2 WS2812B_SK6812E (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a7ed4&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_b7ddcd](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_b7ddcd/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B12 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a7ed4&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_ea3f5a](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_ea3f5a/README.md) | [C1 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

NEO_IN feeds LED2 before LED1. SJ1 and SJ2 select the keys. SJ3 connects J to the pixel input.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

12 blocks · 96 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP5](oomp_normalized/presentation/functional_blocks.html#B3) | Feather bus row | SCL and SDA share the host row with GPIO, EN, USB and VBAT. |
| [MS1](oomp_normalized/presentation/functional_blocks.html#B5) | Feather keys and pixels | SJ1 and SJ2 select the keys. SJ3 can route J to the input of LED2. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B6) | Feather signal row | SCK, MOSI, MISO, RX and TX share the host row with GPIO and reset. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B7) | Keys and pixels | SWITCHA and SWITCHB reach SW1 and SW2. NEO_IN feeds LED2 and NEO_OUT leaves LED1. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED2](oomp_normalized/presentation/functional_blocks.html#B9) → [LED1](oomp_normalized/presentation/functional_blocks.html#B8)

Input side · JP1.3, SJ3.2

Output side · JP1.4
<!-- catalogue-blocks:end -->
