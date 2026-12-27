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

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [radio](../../navigation/board_pattern/radio/README.md) / [fm](../../navigation/board_pattern/radio/fm/README.md) / [sparkfun](../../navigation/board_pattern/radio/fm/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="fabfm modules">](oomp_normalized/presentation/module_square.svg)

[Programming](#programming-blocks) | [Audio](#audio-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Power supply](#power-supply-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks)

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b5deec&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [sparkfun](../../navigation/functional_block/programming/reset/sparkfun/README.md) / [spar_b5deec](../../navigation/functional_block/programming/reset/sparkfun/spar_b5deec/README.md) | R1 10k (unmatched) · C1 0.1uF (unmatched) |
| [B18 · Debug port](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b5deec&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debug_port](../../navigation/functional_block/programming/debug_port/README.md) / [sparkfun](../../navigation/functional_block/programming/debug_port/sparkfun/README.md) / [spar_b5deec](../../navigation/functional_block/programming/debug_port/sparkfun/spar_b5deec/README.md) | J2 AVR_SPI_PRG_6PTH (unmatched) |

### Audio blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Lm386](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b5deec&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [amplifier](../../navigation/functional_block/audio/amplifier/README.md) / [lm386](../../navigation/functional_block/audio/amplifier/lm386/README.md) / [sparkfun](../../navigation/functional_block/audio/amplifier/lm386/sparkfun/README.md) / [spar_b5deec](../../navigation/functional_block/audio/amplifier/lm386/sparkfun/spar_b5deec/README.md) | U1 LM386 (unmatched) · C12 10uF (unmatched) · R2 15k (unmatched) · C7 1nF (unmatched) · C9 0.1uF (unmatched) · C10 0.1uF (unmatched) · R5 10 (unmatched) · C11 220uF (unmatched) · [JP4 M02PTH4](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) · C8 0.1uF (unmatched) · U3 POT_SWITCHPOT_PTH_SWITCH (unmatched) · R3 15k (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b5deec&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_b5deec](../../navigation/functional_block/indicator/activity/sparkfun/spar_b5deec/README.md) | LED1 DNP (unmatched) · R4 DNP-330 (unmatched) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · ATMEGA328P_PDIP_EZ_PB0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b5deec&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega328](../../navigation/functional_block/controller/microcontroller/atmega328/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/atmega328/sparkfun/README.md) / [spar_b5deec](../../navigation/functional_block/controller/microcontroller/atmega328/sparkfun/spar_b5deec/README.md) | IC2 ATMEGA328P_PDIP_EZ_PB0 (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · V_REG_317SINK](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b5deec&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/sparkfun/README.md) / [spar_b5deec](../../navigation/functional_block/power_supply/linear_regulator/sparkfun/spar_b5deec/README.md) | U5 V_REG_317SINK (unmatched) |
| [B13 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b5deec&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_b5deec](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_b5deec/README.md) | C3 0.1uF (unmatched) |
| [B14 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b5deec&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_b5deec](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_b5deec/README.md) | C4 0.1uF (unmatched) |
| [B15 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b5deec&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_b5deec_b15](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_b5deec_b15/README.md) | C5 0.1uF (unmatched) |
| [B16 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b5deec&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_b5deec_b16](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_b5deec_b16/README.md) | C2 100uF (unmatched) |
| [B17 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b5deec&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_b5deec_b17](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_b5deec_b17/README.md) | C6 10uF (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b5deec&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_b5deec](../../navigation/functional_block/configuration/strap/sparkfun/spar_b5deec/README.md) | SJ1 SOLDERJUMPERNO (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Digital I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b5deec&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_b5deec](../../navigation/functional_block/connector/header/sparkfun/spar_b5deec/README.md) | [JP12 M07](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |
| [B8 · Module](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b5deec&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [module](../../navigation/functional_block/connector/module/README.md) / [sparkfun](../../navigation/functional_block/connector/module/sparkfun/README.md) / [spar_b5deec](../../navigation/functional_block/connector/module/sparkfun/spar_b5deec/README.md) | [JP2 M10LOCK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |
| [B9 · Power](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b5deec&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [sparkfun](../../navigation/functional_block/connector/power/sparkfun/README.md) / [spar_b5deec](../../navigation/functional_block/connector/power/sparkfun/spar_b5deec/README.md) | [JP3 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B10 · Power](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b5deec&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [sparkfun](../../navigation/functional_block/connector/power/sparkfun/README.md) / [spar_b5deec_b10](../../navigation/functional_block/connector/power/sparkfun/spar_b5deec_b10/README.md) | J1 POWER_JACKPTH_LOCK (unmatched) |
| [B11 · Uart](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b5deec&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [sparkfun](../../navigation/functional_block/connector/uart/sparkfun/README.md) / [spar_b5deec](../../navigation/functional_block/connector/uart/sparkfun/spar_b5deec/README.md) | JP1 FTDI_BASICPTH (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Rotary encoder](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b5deec&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [rotary_encoder](../../navigation/functional_block/input/rotary_encoder/README.md) / [sparkfun](../../navigation/functional_block/input/rotary_encoder/sparkfun/README.md) / [spar_b5deec](../../navigation/functional_block/input/rotary_encoder/sparkfun/spar_b5deec/README.md) | U2 Encoder (unmatched) |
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
