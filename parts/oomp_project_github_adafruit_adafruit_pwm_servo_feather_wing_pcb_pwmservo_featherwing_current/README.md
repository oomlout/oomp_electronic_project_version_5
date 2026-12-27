# PWMServo Featherwing rev B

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

OOMP matched **10 of 18 eligible references (55.6%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 51 other references. The PCB contains 31 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_16_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1 | 1 | [`electronic_led_0805_green`](https://oom.lt/electronic_led_0805_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin`](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | awaiting render |
| R7 | 1 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R10 | 1 | [`electronic_resistor_0805_470_ohm`](https://oom.lt/electronic_resistor_0805_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R11, R13 | 2 | [`electronic_resistor_array_4_x_0603_convex_220_ohm_8_pin`](https://oom.lt/electronic_resistor_array_4_x_0603_convex_220_ohm_8_pin) | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C2 | CPOL-USE3.5-8 | E3,5-8 | Component family was inferred, but package size was not. |
| J1 | TERMBLOCK_1X2 | TERMBLOCK_1X2-3.5MM | No supported OOMP component family could be inferred. |
| JP1 | HEADER-3X04 | 3X04 | Component family was inferred, but package size was not. |
| JP2 | HEADER-3X04 | 3X04 | Component family was inferred, but package size was not. |
| MS1 | FEATHERWING | FEATHERWING | No supported OOMP component family could be inferred. |
| Q1 | AON7401 | POWERDI3333 | Component family was inferred, but package size was not. |
| SW1 | SWITCH_TACT_SMT4.6X2.8 | BTN_KMR2_4.6X2.8 | No supported OOMP component family could be inferred. |
| U1 | PCA9685 | TSSOP28 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-PWM-Servo-FeatherWing-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bdef94) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_pwm_servo_feather_wing_pcb_pwmservo_featherwing_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [servo_shield](../../navigation/board_pattern/servo_shield/README.md) / [i2c](../../navigation/board_pattern/servo_shield/i2c/README.md) / [adafruit](../../navigation/board_pattern/servo_shield/i2c/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="PWMServo Featherwing modules">](oomp_normalized/presentation/module_square.svg)

[Configuration](#configuration-blocks) | [Indicator](#indicator-blocks) | [Drive](#drive-blocks) | [Analog](#analog-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks) | [Power supply](#power-supply-blocks)

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Resistor array](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bdef94&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [adafruit](../../navigation/functional_block/configuration/resistor_network/adafruit/README.md) / [adaf_bdef94](../../navigation/functional_block/configuration/resistor_network/adafruit/adaf_bdef94/README.md) | [R1 10K](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) |
| [B2 · Resistor array](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bdef94&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [adafruit](../../navigation/functional_block/configuration/resistor_network/adafruit/README.md) / [adaf_bdef94_b2](../../navigation/functional_block/configuration/resistor_network/adafruit/adaf_bdef94_b2/README.md) | [R11 220](https://oom.lt/electronic_resistor_array_4_x_0603_convex_220_ohm_8_pin) |
| [B3 · Resistor array](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bdef94&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [adafruit](../../navigation/functional_block/configuration/resistor_network/adafruit/README.md) / [adaf_bdef94_b3](../../navigation/functional_block/configuration/resistor_network/adafruit/adaf_bdef94_b3/README.md) | [R13 220](https://oom.lt/electronic_resistor_array_4_x_0603_convex_220_ohm_8_pin) |
| [B4 · Resistor array](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bdef94&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [adafruit](../../navigation/functional_block/configuration/resistor_network/adafruit/README.md) / [adaf_c19253](../../navigation/functional_block/configuration/resistor_network/adafruit/adaf_c19253/README.md) | [R2 10K](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) |
| [B8 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bdef94&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [adafruit](../../navigation/functional_block/configuration/address/adafruit/README.md) / [adaf_d6f34a](../../navigation/functional_block/configuration/address/adafruit/adaf_d6f34a/README.md) | SJ_A0 SOLDERJUMPERREFLOW_NOPASTE (unmatched) |
| [B9 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bdef94&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [adafruit](../../navigation/functional_block/configuration/address/adafruit/README.md) / [adaf_d6f34a_b8](../../navigation/functional_block/configuration/address/adafruit/adaf_d6f34a_b8/README.md) | SJ_A1 SOLDERJUMPERREFLOW_NOPASTE (unmatched) |
| [B10 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bdef94&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_d6f34a](../../navigation/functional_block/configuration/strap/adafruit/adaf_d6f34a/README.md) | SJ_A2 SOLDERJUMPERREFLOW_NOPASTE (unmatched) |
| [B11 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bdef94&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_46993b](../../navigation/functional_block/configuration/strap/adafruit/adaf_46993b/README.md) | SJ_A3 SOLDERJUMPERREFLOW_NOPASTE (unmatched) |
| [B12 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bdef94&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_46993b_b16](../../navigation/functional_block/configuration/strap/adafruit/adaf_46993b_b16/README.md) | SJ_A4 SOLDERJUMPERREFLOW_NOPASTE (unmatched) |
| [B13 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bdef94&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_46993b_b17](../../navigation/functional_block/configuration/strap/adafruit/adaf_46993b_b17/README.md) | SJ_A5 SOLDERJUMPERREFLOW_NOPASTE (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bdef94&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [adafruit](../../navigation/functional_block/indicator/status/power/adafruit/README.md) / [adaf_bdef94](../../navigation/functional_block/indicator/status/power/adafruit/adaf_bdef94/README.md) | [LED1 GREEN](https://oom.lt/electronic_led_0805_green) · [R10 470](https://oom.lt/electronic_resistor_0805_470_ohm) |

### Drive blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · PCA9685](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bdef94&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [pwm](../../navigation/functional_block/drive/pwm/README.md) / [pca9685](../../navigation/functional_block/drive/pwm/pca9685/README.md) / [adafruit](../../navigation/functional_block/drive/pwm/pca9685/adafruit/README.md) / [adaf_bdef94](../../navigation/functional_block/drive/pwm/pca9685/adafruit/adaf_bdef94/README.md) | U1 PCA9685 (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bdef94&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_bdef94](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_bdef94/README.md) | [R7 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Feather](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bdef94&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [feather](../../navigation/functional_block/connector/feather/README.md) / [adafruit](../../navigation/functional_block/connector/feather/adafruit/README.md) / [adaf_bdef94](../../navigation/functional_block/connector/feather/adafruit/adaf_bdef94/README.md) | MS1 FEATHERWING (unmatched) |
| [B15 · I²C and supply](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bdef94&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_bdef94](../../navigation/functional_block/connector/header/adafruit/adaf_bdef94/README.md) | [JP4 HEADER-1X12](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |
| [B16 · Feather signal row](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bdef94&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_d6f34a_b14](../../navigation/functional_block/connector/header/adafruit/adaf_d6f34a_b14/README.md) | [JP3 HEADER-1X16ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) |
| [B17 · PWM outputs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bdef94&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_bdef94_b17](../../navigation/functional_block/connector/header/adafruit/adaf_bdef94_b17/README.md) | JP1 HEADER-3X04 (unmatched) |
| [B18 · PWM outputs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bdef94&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_bdef94_b18](../../navigation/functional_block/connector/header/adafruit/adaf_bdef94_b18/README.md) | JP2 HEADER-3X04 (unmatched) |
| [B19 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bdef94&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [adafruit](../../navigation/functional_block/connector/terminal/adafruit/README.md) / [adaf_bdef94](../../navigation/functional_block/connector/terminal/adafruit/adaf_bdef94/README.md) | J1 TERMBLOCK_1X2 (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bdef94&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_d6f34a](../../navigation/functional_block/input/switch/adafruit/adaf_d6f34a/README.md) | SW1 SWITCH_TACT_SMT4.6X2.8 (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bdef94&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_bcd36b_b7](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_bcd36b_b7/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B22 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bdef94&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_741595_b35](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_741595_b35/README.md) | C2 CPOL-USE3.5-8 (unmatched) |
| [B23 · Mosfet](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bdef94&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [mosfet](../../navigation/functional_block/power_supply/mosfet/README.md) / [adafruit](../../navigation/functional_block/power_supply/mosfet/adafruit/README.md) / [adaf_bdef94](../../navigation/functional_block/power_supply/mosfet/adafruit/adaf_bdef94/README.md) | Q1 AON7401 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Q1 separates PWRIN from 5.0V. R7 biases OE. The servo rows use 220 ohm arrays on PWM0–7 only.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

23 blocks · 173 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [MS1](oomp_normalized/presentation/functional_blocks.html#B14) | Feather servo interface | SCL and SDA control PWM alongside VCC, USB supply, VBAT and ground. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B15) | I²C and supply | SCL/SDA reach U1. VBAT and USB are separate from the servo supply. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B16) | Feather signal row | SCK, MOSI, MISO, RX, TX and GPIO contacts pass through from MS1. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B17) | PWM outputs | PWM4–7 reach this row through individual series elements alongside 5.0V and ground. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B18) | PWM outputs | PWM0–3 reach this row through individual series elements alongside 5.0V and ground. |
<!-- catalogue-blocks:end -->
