# Adafruit I2C Quad Rotary Encoder Breakout

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_i2_c_quad_rotary_encoder_breakout_pcb_adafruit_i2_c_quad_rotary_encoder_breakout_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_i2_c_quad_rotary_encoder_breakout_pcb_adafruit_i2_c_quad_rotary_encoder_breakout_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **28 of 35 eligible references (80.0%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 82 other references. The PCB contains 78 footprints. The last render placed 20 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C5, C6, C7 | 4 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C3 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C4 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D2 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| ENC1, ENC2, ENC3, ENC4 | 4 | [`mechanical_mounting_hole_1_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_1_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| JP1, JP5 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2, R3, R4, R5, R6, R7, R8, R9 | 9 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$3, U$17, U$19, U$21 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CONN3 | STEMMA_I2C_QTRA | JST_SH4_RA | Component family was inferred, but package size was not. |
| CONN4 | STEMMA_I2C_QTRA | JST_SH4_RA | Component family was inferred, but package size was not. |
| IC1 | ATTINY8X7-MU | QFN24_4MM | No supported OOMP component family could be inferred. |
| LED1 | WS2812B_SK6812E | NEO3535_REVERSE | Component family was inferred, but package size was not. |
| LED2 | WS2812B_SK6812E | NEO3535_REVERSE | Component family was inferred, but package size was not. |
| LED3 | WS2812B_SK6812E | NEO3535_REVERSE | Component family was inferred, but package size was not. |
| LED4 | WS2812B_SK6812E | NEO3535_REVERSE | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **246 DRC violations** (40 errors and 206 warnings) and **53 unconnected items**. 9 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-I2C-Quad-Rotary-Encoder-Breakout-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=209126) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_i2_c_quad_rotary_encoder_breakout_pcb_adafruit_i2_c_quad_rotary_encoder_breakout_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [input](../../navigation/board_pattern/input/README.md) / [encoder](../../navigation/board_pattern/input/encoder/README.md) / [i2c](../../navigation/board_pattern/input/encoder/i2c/README.md) / [adafruit](../../navigation/board_pattern/input/encoder/i2c/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit I2 C Quad Rotary Encoder Breakout modules">](oomp_normalized/presentation/module_square.svg)

[Indicator](#indicator-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Communication](#communication-blocks) | [Controller](#controller-blocks) | [Analog](#analog-blocks) | [Input](#input-blocks) | [Power supply](#power-supply-blocks) | [Programming](#programming-blocks)

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Addressable led](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=209126&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [adafruit](../../navigation/functional_block/indicator/addressable_led/adafruit/README.md) / [adaf_209126](../../navigation/functional_block/indicator/addressable_led/adafruit/adaf_209126/README.md) | LED1 WS2812B_SK6812E (unmatched) · LED2 WS2812B_SK6812E (unmatched) · LED3 WS2812B_SK6812E (unmatched) · LED4 WS2812B_SK6812E (unmatched) |
| [B6 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=209126&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [adafruit](../../navigation/functional_block/indicator/status/power/adafruit/README.md) / [adaf_ad9943](../../navigation/functional_block/indicator/status/power/adafruit/adaf_ad9943/README.md) | [D2 GREEN](https://oom.lt/electronic_led_0603_green) · [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B7 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=209126&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_209126](../../navigation/functional_block/indicator/activity/adafruit/adaf_209126/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R5 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=209126&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [adafruit](../../navigation/functional_block/configuration/address/adafruit/README.md) / [adaf_209126](../../navigation/functional_block/configuration/address/adafruit/adaf_209126/README.md) | A0 SOLDERJUMPERCLOSED (unmatched) · [R9 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B3 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=209126&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [adafruit](../../navigation/functional_block/configuration/address/adafruit/README.md) / [adaf_209126_b3](../../navigation/functional_block/configuration/address/adafruit/adaf_209126_b3/README.md) | A1 SOLDERJUMPERCLOSED (unmatched) · [R8 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B4 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=209126&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [adafruit](../../navigation/functional_block/configuration/address/adafruit/README.md) / [adaf_209126_b4](../../navigation/functional_block/configuration/address/adafruit/adaf_209126_b4/README.md) | A2 SOLDERJUMPERCLOSED (unmatched) · [R6 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · I2C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=209126&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [stemma_qt](../../navigation/functional_block/connector/i2c/stemma_qt/README.md) / [adafruit](../../navigation/functional_block/connector/i2c/stemma_qt/adafruit/README.md) / [adaf_209126](../../navigation/functional_block/connector/i2c/stemma_qt/adafruit/adaf_209126/README.md) | CONN3 STEMMA_I2C_QTRA (unmatched) · CONN4 STEMMA_I2C_QTRA (unmatched) · [JP1 HEADER-1X670MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) · [JP5 HEADER-1X670MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=209126&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [adafruit](../../navigation/functional_block/communication/i2c/pullups/adafruit/README.md) / [adaf_7f8f78](../../navigation/functional_block/communication/i2c/pullups/adafruit/adaf_7f8f78/README.md) | [R3 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R4 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · ATTINY8X7-MU](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=209126&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [attiny8](../../navigation/functional_block/controller/microcontroller/attiny8/README.md) / [adafruit](../../navigation/functional_block/controller/microcontroller/attiny8/adafruit/README.md) / [adaf_209126](../../navigation/functional_block/controller/microcontroller/attiny8/adafruit/adaf_209126/README.md) | IC1 ATTINY8X7-MU (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=209126&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_209126](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_209126/README.md) | [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Rotary encoder](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=209126&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [rotary_encoder](../../navigation/functional_block/input/rotary_encoder/README.md) / [adafruit](../../navigation/functional_block/input/rotary_encoder/adafruit/README.md) / [adaf_209126](../../navigation/functional_block/input/rotary_encoder/adafruit/adaf_209126/README.md) | ENC1 ENCODER_PLUS_SWITCH_PEC11_BOURNS (unmatched) |
| [B12 · Rotary encoder](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=209126&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [rotary_encoder](../../navigation/functional_block/input/rotary_encoder/README.md) / [adafruit](../../navigation/functional_block/input/rotary_encoder/adafruit/README.md) / [adaf_209126_b12](../../navigation/functional_block/input/rotary_encoder/adafruit/adaf_209126_b12/README.md) | ENC2 ENCODER_PLUS_SWITCH_PEC11_BOURNS (unmatched) |
| [B13 · Rotary encoder](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=209126&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [rotary_encoder](../../navigation/functional_block/input/rotary_encoder/README.md) / [adafruit](../../navigation/functional_block/input/rotary_encoder/adafruit/README.md) / [adaf_209126_b13](../../navigation/functional_block/input/rotary_encoder/adafruit/adaf_209126_b13/README.md) | ENC3 ENCODER_PLUS_SWITCH_PEC11_BOURNS (unmatched) |
| [B14 · Rotary encoder](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=209126&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [rotary_encoder](../../navigation/functional_block/input/rotary_encoder/README.md) / [adafruit](../../navigation/functional_block/input/rotary_encoder/adafruit/README.md) / [adaf_209126_b14](../../navigation/functional_block/input/rotary_encoder/adafruit/adaf_209126_b14/README.md) | ENC4 ENCODER_PLUS_SWITCH_PEC11_BOURNS (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=209126&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_bcd36b](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_bcd36b/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B16 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=209126&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_bcd36b_b7](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_bcd36b_b7/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B17 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=209126&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_bcd36b_b7](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_bcd36b_b7/README.md) | [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B18 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=209126&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_e2fd1b](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_e2fd1b/README.md) | [C1 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B19 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=209126&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_e2fd1b](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_e2fd1b/README.md) | [C5 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B20 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=209126&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_e2fd1b](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_e2fd1b/README.md) | [C6 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B21 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=209126&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_e2fd1b](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_e2fd1b/README.md) | [C7 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Updi bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=209126&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [updi_bias](../../navigation/functional_block/programming/updi_bias/README.md) / [adafruit](../../navigation/functional_block/programming/updi_bias/adafruit/README.md) / [adaf_b4b4d2](../../navigation/functional_block/programming/updi_bias/adafruit/adaf_b4b4d2/README.md) | [R7 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1 and JP5 repeat UPDI and INT. ENC1 to ENC4 map to ROT0 through ROT3, each with independent A, B and switch contacts. R2 biases NEO_IN.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

22 blocks · 135 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B5) | I²C access + UPDI programming | Exposes GND, INT, SCL, SDA, UPDI, VCC · connects to IC1 ATTINY8X7-MU / JP5 HEADER-1X670MIL |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B5) | I²C access + UPDI programming | Exposes GND, INT, SCL, SDA, UPDI, VCC · connects to IC1 ATTINY8X7-MU / JP1 HEADER-1X670MIL |
<!-- catalogue-blocks:end -->
