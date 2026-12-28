# hardware/fabfm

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

OOMP matched **4 of 29 eligible references (13.8%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 39 other references. The PCB contains 40 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3, JP4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP12 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 0.1uF | CAP-PTH-SMALL-KIT | Component family was inferred, but package size was not. |
| C2 | 100uF | CPOL-RADIAL-100UF-25V | Component family was inferred, but package size was not. |
| C3 | 0.1uF | CAP-PTH-SMALL-KIT | Component family was inferred, but package size was not. |
| C4 | 0.1uF | CAP-PTH-SMALL-KIT | Component family was inferred, but package size was not. |
| C5 | 0.1uF | CAP-PTH-SMALL-KIT | Component family was inferred, but package size was not. |
| C6 | 10uF | CPOL-RADIAL-10UF-25V | Component family was inferred, but package size was not. |
| C7 | 1nF | CAP-PTH-SMALL-KIT | Component family was inferred, but package size was not. |
| C8 | 0.1uF | CAP-PTH-SMALL-KIT | Component family was inferred, but package size was not. |
| C9 | 0.1uF | CAP-PTH-SMALL-KIT | Component family was inferred, but package size was not. |
| C10 | 0.1uF | CAP-PTH-SMALL-KIT | Component family was inferred, but package size was not. |
| C11 | 220uF | CPOL-RADIAL-100UF-25V | Component family was inferred, but package size was not. |
| C12 | 10uF | CPOL-RADIAL-10UF-25V | Component family was inferred, but package size was not. |
| IC2 | ATMEGA328P_PDIP_EZ_PB0 | DIL28-EZ-PB0 | No supported OOMP component family could be inferred. |
| J1 | POWER_JACKPTH_LOCK | POWER_JACK_PTH_LOCK | No supported OOMP component family could be inferred. |
| J2 | AVR_SPI_PRG_6PTH | 2X3 | No supported OOMP component family could be inferred. |
| JP1 | FTDI_BASICPTH | FTDI_BASIC | No supported OOMP component family could be inferred. |
| R1 | 10k | AXIAL-0.4 | Component family was inferred, but package size was not. |
| R2 | 15k | AXIAL-0.4 | Component family was inferred, but package size was not. |
| R3 | 15k | AXIAL-0.4 | Component family was inferred, but package size was not. |
| R4 | DNP-330 | AXIAL-0.4 | Component family was inferred, but package size was not. |
| R5 | 10 | AXIAL-0.4 | Component family was inferred, but package size was not. |
| U1 | LM386 | DIP08 | No supported OOMP component family could be inferred. |
| U2 | Encoder | ENCODER-16MM-QUAD | No supported OOMP component family could be inferred. |
| U3 | POT_SWITCHPOT_PTH_SWITCH | POT_PTH_SWITCH | No supported OOMP component family could be inferred. |
| U5 | V_REG_317SINK | TO220-ADJ | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/fabFM-Kit)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b5deec) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_fab_fm_kit_fabfm_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [radio](../../navigation/board_pattern/radio/README.md) / [fm](../../navigation/board_pattern/radio/fm/README.md) / [example_0002](../board_pattern_radio_fm/example/example_0002/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="fabfm modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0736/README.md) · [SPI](../interface_digital_spi/example/example_0322/README.md) · [UART](../interface_digital_uart/example/example_0385/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0594/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0662/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0582/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0268/README.md) |

[Reset](#circuit-1) | [Amplifier](#circuit-2) | [Activity](#circuit-3) | [Microcontroller](#circuit-4) | [Linear regulator](#circuit-5) | [Strap](#circuit-6) | [GPIO header](#circuit-7) | [I²C header](#circuit-8) | [Power header](#circuit-9) | [Power](#circuit-10) | [Uart](#circuit-11) | [Rotary encoder](#circuit-12) | [3.3V rail bypass](#circuit-13) | [VIN rail bypass](#circuit-14) | [Debug port](#circuit-15)

<a name="circuit-1"></a>
### Reset · R1 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reset · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b5deec&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0191](../functional_block_programming_reset/example/example_0191/README.md) | R1 10k (unmatched) · C1 0.1uF (unmatched) |

<a name="circuit-2"></a>
### Amplifier · U1 · LM386

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Amplifier · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b5deec&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [amplifier](../../navigation/functional_block/audio/amplifier/README.md) / [lm386](../../navigation/functional_block/audio/amplifier/lm386/README.md) / [example_0001](../functional_block_audio_amplifier_lm386/example/example_0001/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [5_08_mm](../../navigation/functional_block/connector/unclassified/header/5_08_mm/README.md) | U1 LM386 (unmatched) · C12 10uF (unmatched) · R2 15k (unmatched) · C7 1nF (unmatched) · C9 0.1uF (unmatched) · C10 0.1uF (unmatched) · R5 10 (unmatched) · C11 220uF (unmatched) · [JP4 M02PTH4](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) · C8 0.1uF (unmatched) · U3 POT_SWITCHPOT_PTH_SWITCH (unmatched) · R3 15k (unmatched) |

<a name="circuit-3"></a>
### Activity · LED1 · DNP

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Activity · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b5deec&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0809](../functional_block_indicator_activity/example/example_0809/README.md) | LED1 DNP (unmatched) · R4 DNP-330 (unmatched) |

<a name="circuit-4"></a>
### Microcontroller · IC2 · ATMEGA328P_PDIP_EZ_PB0

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Microcontroller · IC2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b5deec&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega328](../../navigation/functional_block/controller/microcontroller/atmega328/README.md) / [example_0034](../functional_block_controller_microcontroller_atmega328/example/example_0034/README.md) | IC2 ATMEGA328P_PDIP_EZ_PB0 (unmatched) |

<a name="circuit-5"></a>
### Linear regulator · U5 · V_REG_317SINK

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Linear regulator · U5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b5deec&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [example_0103](../functional_block_power_supply_linear_regulator/example/example_0103/README.md) | U5 V_REG_317SINK (unmatched) |

<a name="circuit-6"></a>
### Strap · SJ1 · SOLDERJUMPERNO

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Strap · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b5deec&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0896](../functional_block_configuration_strap/example/example_0896/README.md) | SJ1 SOLDERJUMPERNO (unmatched) |

<a name="circuit-7"></a>
### GPIO header · JP12 · 7 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B7 · GPIO header · JP12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b5deec&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2551](../functional_block_connector_header/example/example_2551/README.md)<br>JP12 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP12 M07](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |

<a name="circuit-8"></a>
### I²C header · JP2 · 10 pads · 2.54 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B8 · I²C header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b5deec&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [module](../../navigation/functional_block/connector/module/README.md) / [example_0001](../functional_block_connector_module/example/example_0001/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [JP2 M10LOCK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |

<a name="circuit-9"></a>
### Power header · JP3 · 2 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Power header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b5deec&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [example_0029](../functional_block_connector_power/example/example_0029/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP3 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-10"></a>
### Power · J1 · POWER_JACKPTH_LOCK

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Power · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b5deec&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [example_0030](../functional_block_connector_power/example/example_0030/README.md) | J1 POWER_JACKPTH_LOCK (unmatched) |

<a name="circuit-11"></a>
### Uart · JP1 · FTDI_BASICPTH

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Uart · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b5deec&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [example_0033](../functional_block_connector_uart/example/example_0033/README.md) | JP1 FTDI_BASICPTH (unmatched) |

<a name="circuit-12"></a>
### Rotary encoder · U2 · Encoder

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Rotary encoder · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b5deec&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [rotary_encoder](../../navigation/functional_block/input/rotary_encoder/README.md) / [example_0012](../functional_block_input_rotary_encoder/example/example_0012/README.md) | U2 Encoder (unmatched) |

<a name="circuit-13"></a>
### 3.3V rail bypass · 2 × 0.1uF · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B13 · 3.3V rail bypass · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b5deec&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1281](../functional_block_power_supply_bypass/example/example_1281/README.md) | C3 0.1uF (unmatched) |
| [B14 · 3.3V rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b5deec&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1281](../functional_block_power_supply_bypass/example/example_1281/README.md) | C4 0.1uF (unmatched) |
| [B17 · 3.3V rail bypass · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b5deec&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1284](../functional_block_power_supply_bypass/example/example_1284/README.md) | C6 10uF (unmatched) |

<a name="circuit-14"></a>
### VIN rail bypass · 0.1uF · 100uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B15 · VIN rail bypass · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b5deec&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1282](../functional_block_power_supply_bypass/example/example_1282/README.md) | C5 0.1uF (unmatched) |
| [B16 · VIN rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b5deec&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1283](../functional_block_power_supply_bypass/example/example_1283/README.md) | C2 100uF (unmatched) |

<a name="circuit-15"></a>
### Debug port · J2 · AVR_SPI_PRG_6PTH

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Debug port · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b5deec&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debug_port](../../navigation/functional_block/programming/debug_port/README.md) / [example_0044](../functional_block_programming_debug_port/example/example_0044/README.md) | J2 AVR_SPI_PRG_6PTH (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP2 exposes SDA, SCL, RST and AOUT for a module. JP12 carries A0 to A3 and D9 to D10. JP1 DTR acts on MCU RESET independently of JP2 RST. U3 also switches RAW to VIN.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

18 blocks · 120 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP4](oomp_normalized/presentation/functional_blocks.html#B2) | Amplified audio output | Connect the amplified signal through C11 and its ground return. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B7) | Digital I/O | Connect external digital inputs or outputs · Exposes A0, A1, A2, A3, D9, D10, GND · connects to IC2 ATMEGA328P_PDIP_EZ_PB0 |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B8) | I²C access | Connect a controller to the clock and data pair · Exposes 3.3V, AOUT, GND, RST, SCL, SDA · connects to IC2 ATMEGA328P_PDIP_EZ_PB0 / R3 15k |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B9) | Power rails | Exposes GND, RAW |
<!-- catalogue-blocks:end -->
