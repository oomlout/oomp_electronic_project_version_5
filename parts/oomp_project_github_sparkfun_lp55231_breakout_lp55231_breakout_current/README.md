# Hardware/LP55231_breakout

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

OOMP matched **10 of 17 eligible references (58.8%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 30 other references. The PCB contains 29 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C4 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3 | 2 | [`electronic_capacitor_0603_470_nano_farad`](https://oom.lt/electronic_capacitor_0603_470_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3 | 3 | [`electronic_resistor_0603_150000_ohm`](https://oom.lt/electronic_resistor_0603_150000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5 | 2 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J2 | USER LED | 1X04_NO_SILK_ALL_ROUND | Component family was inferred, but package size was not. |
| J3 | USER LED | 1X04_NO_SILK_ALL_ROUND | Component family was inferred, but package size was not. |
| J4 | USER LED | 1X04_NO_SILK_ALL_ROUND | Component family was inferred, but package size was not. |
| LED1 | TRICOLOR-5050 | LED-TRICOLOR-5050 | The exact normalized component is not present in the OOMP parts directory. |
| LED2 | TRICOLOR-5050 | LED-TRICOLOR-5050 | The exact normalized component is not present in the OOMP parts directory. |
| LED3 | TRICOLOR-5050 | LED-TRICOLOR-5050 | The exact normalized component is not present in the OOMP parts directory. |
| U1 | LP55231WQFN | WQFN-24 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/LP55231_Breakout)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c0ec) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_lp55231_breakout_lp55231_breakout_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [lighting](../../navigation/board_pattern/lighting/README.md) / [led_driver](../../navigation/board_pattern/lighting/led_driver/README.md) / [sparkfun](../../navigation/board_pattern/lighting/led_driver/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="LP55231 breakout modules">](oomp_normalized/presentation/module_square.svg)

[Lighting](#lighting-blocks) | [Communication](#communication-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Indicator](#indicator-blocks)

### Lighting blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · LED controller](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c0ec&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [led_driver](../../navigation/functional_block/lighting/led_driver/README.md) / [lp55231](../../navigation/functional_block/lighting/led_driver/lp55231/README.md) / [sparkfun](../../navigation/functional_block/lighting/led_driver/lp55231/sparkfun/README.md) / [spar_40c0ec](../../navigation/functional_block/lighting/led_driver/lp55231/sparkfun/spar_40c0ec/README.md) | U1 LP55231WQFN (unmatched) · [C1 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C2 0.47uf](https://oom.lt/electronic_capacitor_0603_470_nano_farad) · [C3 0.47uf](https://oom.lt/electronic_capacitor_0603_470_nano_farad) · [C4 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c0ec&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [sparkfun](../../navigation/functional_block/communication/i2c/pullups/sparkfun/README.md) / [spar_40c0ec](../../navigation/functional_block/communication/i2c/pullups/sparkfun/spar_40c0ec/README.md) | [R4 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R5 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) · JP3 I2C-PULLUPS (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c0ec&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_40c0ec](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_40c0ec/README.md) | [R1 150K](https://oom.lt/electronic_resistor_0603_150000_ohm) |
| [B4 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c0ec&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_40c0ec_b4](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_40c0ec_b4/README.md) | [R2 150K](https://oom.lt/electronic_resistor_0603_150000_ohm) |
| [B5 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c0ec&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_40c0ec_b5](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_40c0ec_b5/README.md) | [R3 150K](https://oom.lt/electronic_resistor_0603_150000_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Signal link](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c0ec&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [signal_link](../../navigation/functional_block/configuration/signal_link/README.md) / [sparkfun](../../navigation/functional_block/configuration/signal_link/sparkfun/README.md) / [spar_40c0ec](../../navigation/functional_block/configuration/signal_link/sparkfun/spar_40c0ec/README.md) | JP4 Defeat LED1 (unmatched) |
| [B7 · Signal link](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c0ec&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [signal_link](../../navigation/functional_block/configuration/signal_link/README.md) / [sparkfun](../../navigation/functional_block/configuration/signal_link/sparkfun/README.md) / [spar_40c0ec_b7](../../navigation/functional_block/configuration/signal_link/sparkfun/spar_40c0ec_b7/README.md) | JP5 Defeat LED2 (unmatched) |
| [B8 · Signal link](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c0ec&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [signal_link](../../navigation/functional_block/configuration/signal_link/README.md) / [sparkfun](../../navigation/functional_block/configuration/signal_link/sparkfun/README.md) / [spar_40c0ec_b8](../../navigation/functional_block/configuration/signal_link/sparkfun/spar_40c0ec_b8/README.md) | JP6 Defeat LED3 (unmatched) |
| [B9 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c0ec&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [sparkfun](../../navigation/functional_block/configuration/address/sparkfun/README.md) / [spar_40c0ec](../../navigation/functional_block/configuration/address/sparkfun/spar_40c0ec/README.md) | JP2 A0 (unmatched) |
| [B10 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c0ec&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [sparkfun](../../navigation/functional_block/configuration/address/sparkfun/README.md) / [spar_40c0ec_b10](../../navigation/functional_block/configuration/address/sparkfun/spar_40c0ec_b10/README.md) | JP1 A1 (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · LED controller](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c0ec&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_40c0ec](../../navigation/functional_block/connector/header/sparkfun/spar_40c0ec/README.md) | [J1 To micro](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B12 · Led](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c0ec&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [led](../../navigation/functional_block/connector/header/led/README.md) / [sparkfun](../../navigation/functional_block/connector/header/led/sparkfun/README.md) / [spar_40c0ec](../../navigation/functional_block/connector/header/led/sparkfun/spar_40c0ec/README.md) | J2 USER LED (unmatched) |
| [B13 · Led](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c0ec&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [led](../../navigation/functional_block/connector/header/led/README.md) / [sparkfun](../../navigation/functional_block/connector/header/led/sparkfun/README.md) / [spar_40c0ec_b13](../../navigation/functional_block/connector/header/led/sparkfun/spar_40c0ec_b13/README.md) | J3 USER LED (unmatched) |
| [B14 · Led](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c0ec&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [led](../../navigation/functional_block/connector/header/led/README.md) / [sparkfun](../../navigation/functional_block/connector/header/led/sparkfun/README.md) / [spar_40c0ec_b14](../../navigation/functional_block/connector/header/led/sparkfun/spar_40c0ec_b14/README.md) | J4 USER LED (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Rgb led](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c0ec&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [rgb_led](../../navigation/functional_block/indicator/rgb_led/README.md) / [sparkfun](../../navigation/functional_block/indicator/rgb_led/sparkfun/README.md) / [spar_40c0ec](../../navigation/functional_block/indicator/rgb_led/sparkfun/spar_40c0ec/README.md) | [LED1 TRICOLOR-5050](https://oom.lt/electronic_led_5050) (candidate) |
| [B16 · Rgb led](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c0ec&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [rgb_led](../../navigation/functional_block/indicator/rgb_led/README.md) / [sparkfun](../../navigation/functional_block/indicator/rgb_led/sparkfun/README.md) / [spar_40c0ec_b16](../../navigation/functional_block/indicator/rgb_led/sparkfun/spar_40c0ec_b16/README.md) | [LED2 TRICOLOR-5050](https://oom.lt/electronic_led_5050) (candidate) |
| [B17 · Rgb led](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c0ec&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [rgb_led](../../navigation/functional_block/indicator/rgb_led/README.md) / [sparkfun](../../navigation/functional_block/indicator/rgb_led/sparkfun/README.md) / [spar_40c0ec_b17](../../navigation/functional_block/indicator/rgb_led/sparkfun/spar_40c0ec_b17/README.md) | [LED3 TRICOLOR-5050](https://oom.lt/electronic_led_5050) (candidate) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP4 to JP6 can ground the common cathodes of LED1 to LED3. J2 to J4 carry parallel user LED outputs. Check link states.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

17 blocks · 96 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B11) | LED controller | SCL and SDA reach U1. EN, INT, TRIG, VCC and VOUT also appear. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B12) | RGB output 1 | R, G and B share LED1. Pin 2 returns ground directly. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B13) | RGB output 2 | R, G and B share LED2. Pin 2 returns ground directly. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B14) | RGB output 3 | R, G and B share LED3. Pin 2 returns ground directly. |
<!-- catalogue-blocks:end -->
