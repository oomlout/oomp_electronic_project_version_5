# Hardware/Top pHAT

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

OOMP matched **17 of 36 eligible references (47.2%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 73 other references. The PCB contains 76 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4, C5, C10, C11, C12 | 6 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6, C7, C8, C9 | 4 | [`electronic_capacitor_0603_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C13 | 1 | [`electronic_capacitor_0603_10_nano_farad`](https://oom.lt/electronic_capacitor_0603_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R4 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3 | 2 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| D2 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| D3 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| D4 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| D5 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| D6 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| J1 | QWIIC | JST04_1MM_RA | JST SH match requires a compatible mating direction, signal pads and mounting tabs. |
| J3 | 2.4" TFT | FPC05040-17204 | No supported OOMP component family could be inferred. |
| LS2 | CVS-1508 | CVS-1508_PCBSPKR | No supported OOMP component family could be inferred. |
| Q2 | 1.1A/60V/600mΩ | SOT23-3 | Component family was inferred, but package size was not. |
| S3 | MOMENTARY-SWITCH-SPST-SMD-5.2MM-TALL | TACTILE_SWITCH_SMD_5.2MM | No supported OOMP component family could be inferred. |
| S4 | MOMENTARY-SWITCH-SPST-SMD-5.2MM-TALL | TACTILE_SWITCH_SMD_5.2MM | No supported OOMP component family could be inferred. |
| S6 | Joystick | JOYSTICK_MINI | No supported OOMP component family could be inferred. |
| U1 | Raspberry Pi Header | RASPBERRY_PI_SHIELD_BOTTOM_ENTRY_NOHOLES | No supported OOMP component family could be inferred. |
| U2 | ADMP401 | ADMP401 | No supported OOMP component family could be inferred. |
| U3 | ADMP401 | ADMP401 | No supported OOMP component family could be inferred. |
| U4 | WM8960 | QFN-32 | No supported OOMP component family could be inferred. |
| U5 | ATTINY84 | SO14 | No supported OOMP component family could be inferred. |
| Y1 | 24 MHz | RESONATOR-SMD-3.2X2.5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Top_pHat)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_top_p_hat_top_p_hat_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [shield](../../navigation/board_pattern/shield/README.md) / [display_audio](../../navigation/board_pattern/shield/display_audio/README.md) / [sparkfun](../../navigation/board_pattern/shield/display_audio/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Top p HAT modules">](oomp_normalized/presentation/module_square.svg)

[Connector](#connector-blocks) | [Communication](#communication-blocks) | [Controller](#controller-blocks) | [Display](#display-blocks) | [Analog](#analog-blocks) | [Audio](#audio-blocks) | [Clock](#clock-blocks) | [Input](#input-blocks) | [Lighting](#lighting-blocks) | [Power supply](#power-supply-blocks) | [Programming](#programming-blocks) | [Test](#test-blocks)

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · I2C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [sparkfun](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/README.md) / [spar_3bd3a0](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/spar_3bd3a0/README.md) | J1 QWIIC (unmatched) |
| [B19 · Raspberry pi](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [raspberry_pi](../../navigation/functional_block/connector/header/raspberry_pi/README.md) / [sparkfun](../../navigation/functional_block/connector/header/raspberry_pi/sparkfun/README.md) / [spar_8a289e](../../navigation/functional_block/connector/header/raspberry_pi/sparkfun/spar_8a289e/README.md) | U1 Raspberry Pi Header (unmatched) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [sparkfun](../../navigation/functional_block/communication/i2c/pullups/sparkfun/README.md) / [spar_8a289e](../../navigation/functional_block/communication/i2c/pullups/sparkfun/spar_8a289e/README.md) | [R2 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R3 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · I2C0 JUMPER-SMT_3_2-NC_TRACE_NO-SILK (unmatched) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · ATTINY84](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [attiny84](../../navigation/functional_block/controller/microcontroller/attiny84/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/attiny84/sparkfun/README.md) / [spar_8a289e](../../navigation/functional_block/controller/microcontroller/attiny84/sparkfun/spar_8a289e/README.md) | U5 ATTINY84 (unmatched) |

### Display blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · 2.4" TFT](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [sparkfun](../../navigation/functional_block/display/panel/sparkfun/README.md) / [spar_8a289e](../../navigation/functional_block/display/panel/sparkfun/spar_8a289e/README.md) | J3 2.4" TFT (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_8a289e](../../navigation/functional_block/analog/capacitor/sparkfun/spar_8a289e/README.md) | [C10 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B6 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_8a289e](../../navigation/functional_block/analog/capacitor/sparkfun/spar_8a289e/README.md) | [C11 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B7 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_8a289e_b7](../../navigation/functional_block/analog/capacitor/sparkfun/spar_8a289e_b7/README.md) | [C1 2.2uF](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) |
| [B8 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_8a289e_b8](../../navigation/functional_block/analog/capacitor/sparkfun/spar_8a289e_b8/README.md) | [C2 2.2uF](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) |
| [B9 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_8a289e_b9](../../navigation/functional_block/analog/capacitor/sparkfun/spar_8a289e_b9/README.md) | [C8 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |
| [B10 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_8a289e_b10](../../navigation/functional_block/analog/capacitor/sparkfun/spar_8a289e_b10/README.md) | [C9 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |
| [B11 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_8a289e](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_8a289e/README.md) | [R1 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B12 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_f4b591](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_f4b591/README.md) | [R4 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B13 · Transistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [sparkfun](../../navigation/functional_block/analog/transistor/sparkfun/README.md) / [spar_8a289e](../../navigation/functional_block/analog/transistor/sparkfun/spar_8a289e/README.md) | Q2 1.1A/60V/600mΩ (unmatched) |

### Audio blocks

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Codec](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [codec](../../navigation/functional_block/audio/codec/README.md) / [sparkfun](../../navigation/functional_block/audio/codec/sparkfun/README.md) / [spar_8a289e](../../navigation/functional_block/audio/codec/sparkfun/spar_8a289e/README.md) | U4 WM8960 (unmatched) |
| [B15 · Microphone](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [microphone](../../navigation/functional_block/audio/microphone/README.md) / [sparkfun](../../navigation/functional_block/audio/microphone/sparkfun/README.md) / [spar_8a289e](../../navigation/functional_block/audio/microphone/sparkfun/spar_8a289e/README.md) | U2 ADMP401 (unmatched) |
| [B16 · Microphone](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [microphone](../../navigation/functional_block/audio/microphone/README.md) / [sparkfun](../../navigation/functional_block/audio/microphone/sparkfun/README.md) / [spar_8a289e_b16](../../navigation/functional_block/audio/microphone/sparkfun/spar_8a289e_b16/README.md) | U3 ADMP401 (unmatched) |
| [B17 · Speaker](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [speaker](../../navigation/functional_block/audio/speaker/README.md) / [sparkfun](../../navigation/functional_block/audio/speaker/sparkfun/README.md) / [spar_8a289e](../../navigation/functional_block/audio/speaker/sparkfun/spar_8a289e/README.md) | LS2 CVS-1508 (unmatched) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Crystal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [sparkfun](../../navigation/functional_block/clock/crystal/sparkfun/README.md) / [spar_8a289e](../../navigation/functional_block/clock/crystal/sparkfun/spar_8a289e/README.md) | Y1 24 MHz (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_8a289e](../../navigation/functional_block/input/switch/sparkfun/spar_8a289e/README.md) | S6 Joystick (unmatched) |
| [B21 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_8a289e_b21](../../navigation/functional_block/input/switch/sparkfun/spar_8a289e_b21/README.md) | S3 MOMENTARY-SWITCH-SPST-SMD-5.2MM-TALL (unmatched) |
| [B22 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_8a289e_b22](../../navigation/functional_block/input/switch/sparkfun/spar_8a289e_b22/README.md) | S4 MOMENTARY-SWITCH-SPST-SMD-5.2MM-TALL (unmatched) |

### Lighting blocks

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Ws2812](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [addressable_led](../../navigation/functional_block/lighting/addressable_led/README.md) / [ws2812](../../navigation/functional_block/lighting/addressable_led/ws2812/README.md) / [sparkfun](../../navigation/functional_block/lighting/addressable_led/ws2812/sparkfun/README.md) / [spar_8a289e](../../navigation/functional_block/lighting/addressable_led/ws2812/sparkfun/spar_8a289e/README.md) | D1 WS2812B (unmatched) |
| [B24 · Ws2812](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [addressable_led](../../navigation/functional_block/lighting/addressable_led/README.md) / [ws2812](../../navigation/functional_block/lighting/addressable_led/ws2812/README.md) / [sparkfun](../../navigation/functional_block/lighting/addressable_led/ws2812/sparkfun/README.md) / [spar_8a289e_b24](../../navigation/functional_block/lighting/addressable_led/ws2812/sparkfun/spar_8a289e_b24/README.md) | D2 WS2812B (unmatched) |
| [B25 · Ws2812](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [addressable_led](../../navigation/functional_block/lighting/addressable_led/README.md) / [ws2812](../../navigation/functional_block/lighting/addressable_led/ws2812/README.md) / [sparkfun](../../navigation/functional_block/lighting/addressable_led/ws2812/sparkfun/README.md) / [spar_8a289e_b25](../../navigation/functional_block/lighting/addressable_led/ws2812/sparkfun/spar_8a289e_b25/README.md) | D3 WS2812B (unmatched) |
| [B26 · Ws2812](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [addressable_led](../../navigation/functional_block/lighting/addressable_led/README.md) / [ws2812](../../navigation/functional_block/lighting/addressable_led/ws2812/README.md) / [sparkfun](../../navigation/functional_block/lighting/addressable_led/ws2812/sparkfun/README.md) / [spar_8a289e_b26](../../navigation/functional_block/lighting/addressable_led/ws2812/sparkfun/spar_8a289e_b26/README.md) | D4 WS2812B (unmatched) |
| [B27 · Ws2812](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [addressable_led](../../navigation/functional_block/lighting/addressable_led/README.md) / [ws2812](../../navigation/functional_block/lighting/addressable_led/ws2812/README.md) / [sparkfun](../../navigation/functional_block/lighting/addressable_led/ws2812/sparkfun/README.md) / [spar_8a289e_b27](../../navigation/functional_block/lighting/addressable_led/ws2812/sparkfun/spar_8a289e_b27/README.md) | D5 WS2812B (unmatched) |
| [B28 · Ws2812](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [addressable_led](../../navigation/functional_block/lighting/addressable_led/README.md) / [ws2812](../../navigation/functional_block/lighting/addressable_led/ws2812/README.md) / [sparkfun](../../navigation/functional_block/lighting/addressable_led/ws2812/sparkfun/README.md) / [spar_8a289e_b28](../../navigation/functional_block/lighting/addressable_led/ws2812/sparkfun/spar_8a289e_b28/README.md) | D6 WS2812B (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B29 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_408fd1](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_408fd1/README.md) | [C12 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B30 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_12e84b](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_12e84b/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B31 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_12e84b](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_12e84b/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B32 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_12e84b](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_12e84b/README.md) | [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B33 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_814b21](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_814b21/README.md) | [C13 10nF](https://oom.lt/electronic_capacitor_0603_10_nano_farad) |
| [B34 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_8a289e](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_8a289e/README.md) | [C6 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |
| [B35 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_8a289e](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_8a289e/README.md) | [C7 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B36 · Debug port](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debug_port](../../navigation/functional_block/programming/debug_port/README.md) / [sparkfun](../../navigation/functional_block/programming/debug_port/sparkfun/README.md) / [spar_8a289e](../../navigation/functional_block/programming/debug_port/sparkfun/spar_8a289e/README.md) | J2 AVR_SPI_PROG_3X2TESTPOINTS (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B37 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_336e10_b21](../../navigation/functional_block/test/contact/sparkfun/spar_336e10_b21/README.md) | TP1 TEST-POINT3X5 (unmatched) |
| [B38 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_8a289e](../../navigation/functional_block/test/contact/sparkfun/spar_8a289e/README.md) | TP10 TEST-POINT3X5 (unmatched) |
| [B39 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_8a289e_b39](../../navigation/functional_block/test/contact/sparkfun/spar_8a289e_b39/README.md) | TP11 TEST-POINT3X5 (unmatched) |
| [B40 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_8a289e_b40](../../navigation/functional_block/test/contact/sparkfun/spar_8a289e_b40/README.md) | TP12 TEST-POINT3X5 (unmatched) |
| [B41 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B41)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_8a289e_b41](../../navigation/functional_block/test/contact/sparkfun/spar_8a289e_b41/README.md) | TP13 TEST-POINT3X5 (unmatched) |
| [B42 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B42)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_8a289e_b42](../../navigation/functional_block/test/contact/sparkfun/spar_8a289e_b42/README.md) | TP14 TEST-POINT3X5 (unmatched) |
| [B43 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B43)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_8a289e_b43](../../navigation/functional_block/test/contact/sparkfun/spar_8a289e_b43/README.md) | TP15 TEST-POINT3X5 (unmatched) |
| [B44 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B44)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_336e10](../../navigation/functional_block/test/contact/sparkfun/spar_336e10/README.md) | TP2 TEST-POINT3X5 (unmatched) |
| [B45 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B45)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_8a289e_b45](../../navigation/functional_block/test/contact/sparkfun/spar_8a289e_b45/README.md) | TP3 TEST-POINT3X5 (unmatched) |
| [B46 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B46)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_8a289e_b46](../../navigation/functional_block/test/contact/sparkfun/spar_8a289e_b46/README.md) | TP4 TEST-POINT3X5 (unmatched) |
| [B47 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B47)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_8a289e_b47](../../navigation/functional_block/test/contact/sparkfun/spar_8a289e_b47/README.md) | TP5 TEST-POINT3X5 (unmatched) |
| [B48 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B48)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_8a289e_b48](../../navigation/functional_block/test/contact/sparkfun/spar_8a289e_b48/README.md) | TP6 TEST-POINT3X5 (unmatched) |
| [B49 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B49)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_8a289e_b49](../../navigation/functional_block/test/contact/sparkfun/spar_8a289e_b49/README.md) | TP7 TEST-POINT3X5 (unmatched) |
| [B50 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B50)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_8a289e_b50](../../navigation/functional_block/test/contact/sparkfun/spar_8a289e_b50/README.md) | TP8 TEST-POINT3X5 (unmatched) |
| [B51 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B51)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_8a289e_b51](../../navigation/functional_block/test/contact/sparkfun/spar_8a289e_b51/README.md) | TP9 TEST-POINT3X5 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U4 handles codec audio and J3 handles TFT SPI. U5 has ISP test pads J2 on MISO, SCL, SDA and reset. Check bus sharing.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

51 blocks · 235 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U1](oomp_normalized/presentation/functional_blocks.html#B19) | Pi host | SDA and SCL are shared. SCK, SDI and SDO reach J3. ADC-DAT, DAC-DAT, BCLK and DAC-LRC carry audio. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[D1](oomp_normalized/presentation/functional_blocks.html#B23) → [D2](oomp_normalized/presentation/functional_blocks.html#B24) → [D3](oomp_normalized/presentation/functional_blocks.html#B25) → [D4](oomp_normalized/presentation/functional_blocks.html#B26) → [D5](oomp_normalized/presentation/functional_blocks.html#B27) → [D6](oomp_normalized/presentation/functional_blocks.html#B28)

Input side · TP7.P$1, U1.32

Output side · no further contact on this net
<!-- catalogue-blocks:end -->
