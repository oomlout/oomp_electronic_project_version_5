# Hardware/MrRoboto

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

OOMP matched **13 of 29 eligible references (44.8%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 35 other references. The PCB contains 40 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C10 | 4 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_diode_schottky_sma_onsemi_mbra140t3g`](https://oom.lt/electronic_diode_schottky_sma_onsemi_mbra140t3g) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| JP1, JP2, JP4, JP5 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP9 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R6 | 2 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C5 | 68uF | EIA3528 | Component family was inferred, but package size was not. |
| IC1 | NCP1402 | SOT23-5 | No supported OOMP component family could be inferred. |
| JP3 | JST-PTH | JST-2-PTH-KIT | No supported OOMP component family could be inferred. |
| L1 | 47uH | CR54 | Component family was inferred, but package size was not. |
| LED2 | RED | LED5MM-KIT | Component family was inferred, but package size was not. |
| LED3 | RED | LED5MM-KIT | Component family was inferred, but package size was not. |
| Q1 | TRANSISTOR_NPNSOT23 | SOT23 | Component family was inferred, but package size was not. |
| R1 | 1k | AXIAL-0.3-KIT | Component family was inferred, but package size was not. |
| R3 | 1k | AXIAL-0.3-KIT | Component family was inferred, but package size was not. |
| R4 | TRIMPOT-2 | TRIMPOT_TC33 | PCB pad count or mounting type conflicts with the inferred part. |
| R5 | PHOTOCELLPTH | PHOTOCELL-KIT | Component family was inferred, but package size was not. |
| SG1 | BUZZER | BUZZER-12MM-NS-KIT | No supported OOMP component family could be inferred. |
| U1 | ATmega328 | TQFP32-08 | No supported OOMP component family could be inferred. |
| U3 | LCD-8x2 | LCD-8X2-KIT | No supported OOMP component family could be inferred. |
| U4 | TMP36TO-92-KIT | TO-92-KIT | No supported OOMP component family could be inferred. |
| Y1 | 16mhz | RESONATOR-SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Mr.Roboto)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bda88a) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_mr_roboto_mr_roboto_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display](../../navigation/board_pattern/display/README.md) / [lcd](../../navigation/board_pattern/display/lcd/README.md) / [example_0009](../board_pattern_display_lcd/example/example_0009/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Mr Roboto modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [SPI](../interface_digital_spi/example/example_0336/README.md) · [UART](../interface_digital_uart/example/example_0393/README.md) |
| [Component role](../component_role/README.md) | [Indicator LED](../component_role_indicator_led/example/example_0697/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0695/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0465/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0607/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0279/README.md) |

**Still to verify** · Confirm IC1 NCP1402 value against NCP1400 library device before reuse.

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Switching converter](#circuit-1) | [Reset](#circuit-2) | [Activity](#circuit-3) | [Microcontroller](#circuit-4) | [Panel](#circuit-5) | [Backlight](#circuit-6) | [Environmental sensor](#circuit-7) | [Rail bias](#circuit-8) | [Reference filter](#circuit-9) | [Buzzer](#circuit-10) | [Resonator](#circuit-11) | [Power · JST](#circuit-12) | [UART header](#circuit-13) | [Potentiometer](#circuit-14) | [VIN rail bypass](#circuit-15) | [Test contacts](#circuit-16)

<a name="circuit-1"></a>
### Switching converter · IC1 · NCP1402

A switching converter changes the supply voltage.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Switching converter · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bda88a&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [boost](../../navigation/functional_block/power_supply/switching_converter/boost/README.md) / [ncp1402](../../navigation/functional_block/power_supply/switching_converter/boost/ncp1402/README.md) / [example_0001](../functional_block_power_supply_switching_converter_boost_ncp1402/example/example_0001/README.md)<br>↳ Output bypass · C5 68uF · VCC to GND (inferred, 3.00 mm) | IC1 NCP1402 (unmatched) · L1 47uH (unmatched) · [D1 MBRA140](https://oom.lt/electronic_diode_schottky_sma_onsemi_mbra140t3g) |
| [B19 · Local bypass for IC1 (inferred) · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bda88a&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1292](../functional_block_power_supply_bypass/example/example_1292/README.md) | C5 68uF (unmatched) |

<a name="circuit-2"></a>
### Reset · R2 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Reset · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bda88a&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0194](../functional_block_programming_reset/example/example_0194/README.md) | [R2 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-3"></a>
### Activity · 2 × RED

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Activity · LED2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bda88a&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0823](../functional_block_indicator_activity/example/example_0823/README.md) | LED2 RED (unmatched) · R1 1k (unmatched) · JP6 JUMPER-2SMD-NO-NS (unmatched) · JP7 JUMPER-2SMD-NO-NS (unmatched) |
| [B4 · Activity · LED3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bda88a&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0824](../functional_block_indicator_activity/example/example_0824/README.md) | LED3 RED (unmatched) · R3 1k (unmatched) · JP8 JUMPER-2SMD-NO-NS (unmatched) · JP10 JUMPER-2SMD-NO-NS (unmatched) |

<a name="circuit-4"></a>
### Microcontroller · U1 · ATmega328

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Microcontroller · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bda88a&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega328](../../navigation/functional_block/controller/microcontroller/atmega328/README.md) / [example_0035](../functional_block_controller_microcontroller_atmega328/example/example_0035/README.md)<br>↳ Local bypass · C10 0.1uF · VCC to GND (inferred, 3.32 mm)<br>↳ Local bypass · C3 0.1uF · VCC to GND | U1 ATmega328 (unmatched) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B17 · Local bypass for U1 (inferred) · C10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bda88a&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1290](../functional_block_power_supply_bypass/example/example_1290/README.md) | [C10 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-5"></a>
### Panel · U3 · LCD-8x2

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Panel · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bda88a&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [example_0056](../functional_block_display_panel/example/example_0056/README.md) | U3 LCD-8x2 (unmatched) |

<a name="circuit-6"></a>
### Backlight · Q1 · TRANSISTOR_NPNSOT23

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Backlight · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bda88a&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [backlight](../../navigation/functional_block/drive/backlight/README.md) / [example_0043](../functional_block_drive_backlight/example/example_0043/README.md) | Q1 TRANSISTOR_NPNSOT23 (unmatched) |

<a name="circuit-7"></a>
### Environmental sensor · U4 · TMP36TO-92-KIT

The sensor measures environmental conditions and makes the readings available to the host.

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Environmental sensor · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bda88a&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [environmental](../../navigation/functional_block/sensor/environmental/README.md) / [tmp36](../../navigation/functional_block/sensor/environmental/tmp36/README.md) / [example_0003](../functional_block_sensor_environmental_tmp36/example/example_0003/README.md) | U4 TMP36TO-92-KIT (unmatched) |

<a name="circuit-8"></a>
### Rail bias · 10k · PHOTOCELLPTH

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Rail bias · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bda88a&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1797](../functional_block_analog_rail_bias/example/example_1797/README.md) | [R6 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B10 · Rail bias · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bda88a&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1798](../functional_block_analog_rail_bias/example/example_1798/README.md) | R5 PHOTOCELLPTH (unmatched) |

<a name="circuit-9"></a>
### Reference filter · C1 · 0.1uF

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Reference filter · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bda88a&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [reference_filter](../../navigation/functional_block/analog/reference_filter/README.md) / [example_0021](../functional_block_analog_reference_filter/example/example_0021/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-10"></a>
### Buzzer · SG1 · BUZZER

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Buzzer · SG1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bda88a&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [buzzer](../../navigation/functional_block/audio/buzzer/README.md) / [example_0020](../functional_block_audio_buzzer/example/example_0020/README.md) | SG1 BUZZER (unmatched) |

<a name="circuit-11"></a>
### Resonator · Y1 · 16mhz

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Resonator · Y1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bda88a&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [resonator](../../navigation/functional_block/clock/resonator/README.md) / [example_0036](../functional_block_clock_resonator/example/example_0036/README.md) | Y1 16mhz (unmatched) |

<a name="circuit-12"></a>
### Power · JST · JP3 · 2 pads · 2 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Power · JST · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bda88a&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0381](../functional_block_connector_contact/example/example_0381/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [jst](../../navigation/functional_block/connector/power/jst/README.md) / [2_mm](../../navigation/functional_block/connector/power/jst/2_mm/README.md) | JP3 JST-PTH (unmatched) |

<a name="circuit-13"></a>
### UART header · JP9 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B15 · UART header · JP9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bda88a&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [example_0034](../functional_block_connector_uart/example/example_0034/README.md)<br>JP9 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [JP9 Program](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-14"></a>
### Potentiometer · R4 · TRIMPOT-2

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Potentiometer · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bda88a&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [potentiometer](../../navigation/functional_block/input/potentiometer/README.md) / [example_0010](../functional_block_input_potentiometer/example/example_0010/README.md) | R4 TRIMPOT-2 (unmatched) |

<a name="circuit-15"></a>
### VIN rail bypass · C4 · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B18 · VIN rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bda88a&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1291](../functional_block_power_supply_bypass/example/example_1291/README.md) | [C4 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |

<a name="circuit-16"></a>
### Test contacts · TP1 · TP

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bda88a&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1010](../functional_block_test_contact/example/example_1010/README.md) | TP1 TP (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP9 takes serial and DTR reset. SPI pins serve the LCD alongside D4, D7 and D8. R4 controls contrast. A1 reaches TMP36 while A0 senses the divider. U1 pads 19 and 22 are singletons. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

20 blocks · 114 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm IC1 NCP1402 value against NCP1400 library device before reuse.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP9](oomp_normalized/presentation/functional_blocks.html#B15) | UART serial | Connect serial transmit and receive lines · Exposes DTR, GND, RX-I, TX-O, VCC · connects to U1 ATmega328 / C2 0.1uF |
<!-- catalogue-blocks:end -->
