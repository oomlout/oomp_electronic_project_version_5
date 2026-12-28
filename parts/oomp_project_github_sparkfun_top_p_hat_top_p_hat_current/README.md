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

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [shield](../../navigation/board_pattern/shield/README.md) / [display_audio](../../navigation/board_pattern/shield/display_audio/README.md) / [example_0001](../board_pattern_shield_display_audio/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Top p HAT modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0555/README.md) |
| [Form factor](../form_factor/README.md) | [Raspberry Pi HAT](../form_factor_raspberry_pi_hat/example/example_0008/README.md) |
| [Connector standard](../connector_standard/README.md) | [Raspberry Pi 40-pin](../connector_standard_expansion_raspberry_pi_40_pin/example/example_0018/README.md) · [Qwiic](../connector_standard_i2c_qwiic/example/example_0135/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0258/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0498/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0200/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[I²C · JST](#circuit-1) | [Pullups · I²C](#circuit-2) | [Microcontroller](#circuit-3) | [Panel](#circuit-4) | [Capacitor](#circuit-5) | [Rail bias](#circuit-6) | [Transistor](#circuit-7) | [Codec](#circuit-8) | [Microphone](#circuit-9) | [Speaker](#circuit-10) | [Crystal](#circuit-11) | [Power and data header](#circuit-12) | [Switch](#circuit-13) | [Addressable LED](#circuit-14) | [3.3V rail bypass](#circuit-15) | [5V rail bypass](#circuit-16) | [Debug port](#circuit-17) | [Test contacts](#circuit-18)

<a name="circuit-1"></a>
### I²C · JST · J1 · 4 pads · 1 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · I²C · JST · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [example_0059](../functional_block_connector_i2c_qwiic/example/example_0059/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J1 QWIIC (unmatched) |

<a name="circuit-2"></a>
### Pullups · I²C · R2 · 4.7k

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Pullups · I²C · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0237](../functional_block_communication_i2c_pullups/example/example_0237/README.md) | [R2 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R3 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · I2C0 JUMPER-SMT_3_2-NC_TRACE_NO-SILK (unmatched) |

<a name="circuit-3"></a>
### Microcontroller · U5 · ATTINY84

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Microcontroller · U5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [attiny84](../../navigation/functional_block/controller/microcontroller/attiny84/README.md) / [example_0005](../functional_block_controller_microcontroller_attiny84/example/example_0005/README.md) | U5 ATTINY84 (unmatched) |

<a name="circuit-4"></a>
### Panel · J3 · 2.4" TFT

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Panel · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [example_0055](../functional_block_display_panel/example/example_0055/README.md) | J3 2.4" TFT (unmatched) |

<a name="circuit-5"></a>
### Capacitor · 2 × 0.1uF · 2 × 2.2uF + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Capacitor · C10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1361](../functional_block_analog_capacitor/example/example_1361/README.md) | [C10 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B6 · Capacitor · C11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1361](../functional_block_analog_capacitor/example/example_1361/README.md) | [C11 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B7 · Capacitor · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1363](../functional_block_analog_capacitor/example/example_1363/README.md) | [C1 2.2uF](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) |
| [B8 · Capacitor · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1364](../functional_block_analog_capacitor/example/example_1364/README.md) | [C2 2.2uF](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) |
| [B9 · Capacitor · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1365](../functional_block_analog_capacitor/example/example_1365/README.md) | [C8 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |
| [B10 · Capacitor · C9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1362](../functional_block_analog_capacitor/example/example_1362/README.md) | [C9 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |

<a name="circuit-6"></a>
### Rail bias · 2 × 10k

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Rail bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1552](../functional_block_analog_rail_bias/example/example_1552/README.md) | [R1 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B12 · Rail bias · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_2082](../functional_block_analog_rail_bias/example/example_2082/README.md) | [R4 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-7"></a>
### Transistor · Q2 · 1.1A/60V/600mΩ

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Transistor · Q2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [example_0265](../functional_block_analog_transistor/example/example_0265/README.md) | Q2 1.1A/60V/600mΩ (unmatched) |

<a name="circuit-8"></a>
### Codec · U4 · WM8960

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Codec · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [codec](../../navigation/functional_block/audio/codec/README.md) / [example_0002](../functional_block_audio_codec/example/example_0002/README.md)<br>↳ Local bypass · C3 0.1uF · 3.3V to GND (inferred, 1.54 mm) | U4 WM8960 (unmatched) |
| [B30 · Local bypass for U4 (inferred) · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0959](../functional_block_power_supply_bypass/example/example_0959/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-9"></a>
### Microphone · 2 × ADMP401

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Microphone · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [microphone](../../navigation/functional_block/audio/microphone/README.md) / [example_0023](../functional_block_audio_microphone/example/example_0023/README.md) | U2 ADMP401 (unmatched) |
| [B16 · Microphone · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [microphone](../../navigation/functional_block/audio/microphone/README.md) / [example_0024](../functional_block_audio_microphone/example/example_0024/README.md) | U3 ADMP401 (unmatched) |

<a name="circuit-10"></a>
### Speaker · LS2 · CVS-1508

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Speaker · LS2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [speaker](../../navigation/functional_block/audio/speaker/README.md) / [example_0012](../functional_block_audio_speaker/example/example_0012/README.md) | LS2 CVS-1508 (unmatched) |

<a name="circuit-11"></a>
### Crystal · Y1 · 24 MHz

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Crystal · Y1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0141](../functional_block_clock_crystal/example/example_0141/README.md) | Y1 24 MHz (unmatched) |

<a name="circuit-12"></a>
### Power and data header · U1 · 40 pads

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Power and data header · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [raspberry_pi](../../navigation/functional_block/connector/header/raspberry_pi/README.md) / [example_0017](../functional_block_connector_header_raspberry_pi/example/example_0017/README.md)<br>U1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) | U1 Raspberry Pi Header (unmatched) |

<a name="circuit-13"></a>
### Switch · 2 × MOMENTARY-SWITCH-SPST-SMD-5.2MM-TALL · Joystick

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Switch · S6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0593](../functional_block_input_switch/example/example_0593/README.md) | S6 Joystick (unmatched) |
| [B21 · Switch · S3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0594](../functional_block_input_switch/example/example_0594/README.md) | S3 MOMENTARY-SWITCH-SPST-SMD-5.2MM-TALL (unmatched) |
| [B22 · Switch · S4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0595](../functional_block_input_switch/example/example_0595/README.md) | S4 MOMENTARY-SWITCH-SPST-SMD-5.2MM-TALL (unmatched) |

<a name="circuit-14"></a>
### Addressable LED · 6 × WS2812B

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Addressable LED · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [addressable_led](../../navigation/functional_block/lighting/addressable_led/README.md) / [ws2812](../../navigation/functional_block/lighting/addressable_led/ws2812/README.md) / [example_0085](../functional_block_lighting_addressable_led_ws2812/example/example_0085/README.md) | D1 WS2812B (unmatched) |
| [B24 · Addressable LED · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [addressable_led](../../navigation/functional_block/lighting/addressable_led/README.md) / [ws2812](../../navigation/functional_block/lighting/addressable_led/ws2812/README.md) / [example_0086](../functional_block_lighting_addressable_led_ws2812/example/example_0086/README.md) | D2 WS2812B (unmatched) |
| [B25 · Addressable LED · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [addressable_led](../../navigation/functional_block/lighting/addressable_led/README.md) / [ws2812](../../navigation/functional_block/lighting/addressable_led/ws2812/README.md) / [example_0087](../functional_block_lighting_addressable_led_ws2812/example/example_0087/README.md) | D3 WS2812B (unmatched) |
| [B26 · Addressable LED · D4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [addressable_led](../../navigation/functional_block/lighting/addressable_led/README.md) / [ws2812](../../navigation/functional_block/lighting/addressable_led/ws2812/README.md) / [example_0088](../functional_block_lighting_addressable_led_ws2812/example/example_0088/README.md) | D4 WS2812B (unmatched) |
| [B27 · Addressable LED · D5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [addressable_led](../../navigation/functional_block/lighting/addressable_led/README.md) / [ws2812](../../navigation/functional_block/lighting/addressable_led/ws2812/README.md) / [example_0089](../functional_block_lighting_addressable_led_ws2812/example/example_0089/README.md) | D5 WS2812B (unmatched) |
| [B28 · Addressable LED · D6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [addressable_led](../../navigation/functional_block/lighting/addressable_led/README.md) / [ws2812](../../navigation/functional_block/lighting/addressable_led/ws2812/README.md) / [example_0090](../functional_block_lighting_addressable_led_ws2812/example/example_0090/README.md) | D6 WS2812B (unmatched) |

<a name="circuit-15"></a>
### 3.3V rail bypass · 3 × 0.1uF · 10nF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B29 · 3.3V rail bypass · C12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1051](../functional_block_power_supply_bypass/example/example_1051/README.md) | [C12 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B31 · 3.3V rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0959](../functional_block_power_supply_bypass/example/example_0959/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B32 · 3.3V rail bypass · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0959](../functional_block_power_supply_bypass/example/example_0959/README.md) | [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B33 · 3.3V rail bypass · C13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1191](../functional_block_power_supply_bypass/example/example_1191/README.md) | [C13 10nF](https://oom.lt/electronic_capacitor_0603_10_nano_farad) |

<a name="circuit-16"></a>
### 5V rail bypass · 2 × 4.7uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B34 · 5V rail bypass · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1215](../functional_block_power_supply_bypass/example/example_1215/README.md) | [C6 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |
| [B35 · 5V rail bypass · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1215](../functional_block_power_supply_bypass/example/example_1215/README.md) | [C7 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |

<a name="circuit-17"></a>
### Debug port · J2 · AVR_SPI_PROG_3X2TESTPOINTS

| Circuit and taxonomy | Components |
|---|---|
| [B36 · Debug port · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debug_port](../../navigation/functional_block/programming/debug_port/README.md) / [example_0038](../functional_block_programming_debug_port/example/example_0038/README.md) | J2 AVR_SPI_PROG_3X2TESTPOINTS (unmatched) |

<a name="circuit-18"></a>
### Test contacts · 15 × TEST-POINT3X5

| Circuit and taxonomy | Components |
|---|---|
| [B37 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0644](../functional_block_test_contact/example/example_0644/README.md) | TP1 TEST-POINT3X5 (unmatched) |
| [B38 · Test contacts · TP10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0843](../functional_block_test_contact/example/example_0843/README.md) | TP10 TEST-POINT3X5 (unmatched) |
| [B39 · Test contacts · TP11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0844](../functional_block_test_contact/example/example_0844/README.md) | TP11 TEST-POINT3X5 (unmatched) |
| [B40 · Test contacts · TP12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0845](../functional_block_test_contact/example/example_0845/README.md) | TP12 TEST-POINT3X5 (unmatched) |
| [B41 · Test contacts · TP13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B41)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0846](../functional_block_test_contact/example/example_0846/README.md) | TP13 TEST-POINT3X5 (unmatched) |
| [B42 · Test contacts · TP14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B42)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0847](../functional_block_test_contact/example/example_0847/README.md) | TP14 TEST-POINT3X5 (unmatched) |
| [B43 · Test contacts · TP15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B43)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0848](../functional_block_test_contact/example/example_0848/README.md) | TP15 TEST-POINT3X5 (unmatched) |
| [B44 · Test contacts · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B44)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0643](../functional_block_test_contact/example/example_0643/README.md) | TP2 TEST-POINT3X5 (unmatched) |
| [B45 · Test contacts · TP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B45)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0849](../functional_block_test_contact/example/example_0849/README.md) | TP3 TEST-POINT3X5 (unmatched) |
| [B46 · Test contacts · TP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B46)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0850](../functional_block_test_contact/example/example_0850/README.md) | TP4 TEST-POINT3X5 (unmatched) |
| [B47 · Test contacts · TP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B47)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0851](../functional_block_test_contact/example/example_0851/README.md) | TP5 TEST-POINT3X5 (unmatched) |
| [B48 · Test contacts · TP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B48)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0852](../functional_block_test_contact/example/example_0852/README.md) | TP6 TEST-POINT3X5 (unmatched) |
| [B49 · Test contacts · TP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B49)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0853](../functional_block_test_contact/example/example_0853/README.md) | TP7 TEST-POINT3X5 (unmatched) |
| [B50 · Test contacts · TP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B50)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0854](../functional_block_test_contact/example/example_0854/README.md) | TP8 TEST-POINT3X5 (unmatched) |
| [B51 · Test contacts · TP9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a289e&block=B51)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0855](../functional_block_test_contact/example/example_0855/README.md) | TP9 TEST-POINT3X5 (unmatched) |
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
