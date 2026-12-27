# Hardware/Graphic LCD Backpack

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

OOMP matched **8 of 16 eligible references (50.0%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 21 other references. The PCB contains 27 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_20_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| JP1 | M04SMD | 1X04-SMD | PCB pad count or mounting type conflicts with the inferred part. |
| JP4 | M10X2SPECIAL | 2X10_LOCK_SPECIAL | No supported OOMP component family could be inferred. |
| Q1 | TRANSISTOR_PNPSMD | SOT23-3 | Component family was inferred, but package size was not. |
| R3 | TRIMPOTSMD | TRIMPOT-3MM | PCB pad count or mounting type conflicts with the inferred part. |
| U1 | V_REG_LDOSMD | SOT23-5 | No supported OOMP component family could be inferred. |
| U2 | ATMEGA168 | TQFP32-08 | No supported OOMP component family could be inferred. |
| U$2 | AVR_SPI_PRG_6PTH | 2X3 | No supported OOMP component family could be inferred. |
| Y1 | RESONATORSMD | RESONATOR-SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/GraphicLCD_Serial_Backpack)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9e331d) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_graphic_lcd_serial_backpack_graphic_lcd_backpack_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display_breakout](../../navigation/board_pattern/display_breakout/README.md) / [uart](../../navigation/board_pattern/display_breakout/uart/README.md) / [sparkfun](../../navigation/board_pattern/display_breakout/uart/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Graphic LCD Backpack modules">](oomp_normalized/presentation/module_square.svg)

[Drive](#drive-blocks) | [Configuration](#configuration-blocks) | [Controller](#controller-blocks) | [Power supply](#power-supply-blocks) | [Clock](#clock-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks) | [Programming](#programming-blocks) | [Test](#test-blocks)

### Drive blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Backlight](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9e331d&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [backlight](../../navigation/functional_block/drive/backlight/README.md) / [sparkfun](../../navigation/functional_block/drive/backlight/sparkfun/README.md) / [spar_9e331d](../../navigation/functional_block/drive/backlight/sparkfun/spar_9e331d/README.md) | Q1 TRANSISTOR_PNPSMD (unmatched) · [R2 330](https://oom.lt/electronic_resistor_0603_330_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Pulldown](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9e331d&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pulldown](../../navigation/functional_block/configuration/pulldown/README.md) / [sparkfun](../../navigation/functional_block/configuration/pulldown/sparkfun/README.md) / [spar_9e331d](../../navigation/functional_block/configuration/pulldown/sparkfun/spar_9e331d/README.md) | SJ1 SOLDERJUMPERNC2 (unmatched) · [R4 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · ATMEGA168](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9e331d&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega168](../../navigation/functional_block/controller/microcontroller/atmega168/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/atmega168/sparkfun/README.md) / [spar_9e331d](../../navigation/functional_block/controller/microcontroller/atmega168/sparkfun/spar_9e331d/README.md) | U2 ATMEGA168 (unmatched) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · V_REG_LDOSMD](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9e331d&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/sparkfun/README.md) / [spar_9e331d](../../navigation/functional_block/power_supply/linear_regulator/sparkfun/spar_9e331d/README.md) | U1 V_REG_LDOSMD (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C4 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Resonator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9e331d&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [resonator](../../navigation/functional_block/clock/resonator/README.md) / [sparkfun](../../navigation/functional_block/clock/resonator/sparkfun/README.md) / [spar_9e331d](../../navigation/functional_block/clock/resonator/sparkfun/spar_9e331d/README.md) | Y1 RESONATORSMD (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Display](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9e331d&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [display](../../navigation/functional_block/connector/display/README.md) / [sparkfun](../../navigation/functional_block/connector/display/sparkfun/README.md) / [spar_9e331d](../../navigation/functional_block/connector/display/sparkfun/spar_9e331d/README.md) | JP4 M10X2SPECIAL (unmatched) |
| [B7 · Display](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9e331d&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [display](../../navigation/functional_block/connector/display/README.md) / [sparkfun](../../navigation/functional_block/connector/display/sparkfun/README.md) / [spar_9e331d_b7](../../navigation/functional_block/connector/display/sparkfun/spar_9e331d_b7/README.md) | [JP3 M20SPECIAL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) |
| [B8 · Uart](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9e331d&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [sparkfun](../../navigation/functional_block/connector/uart/sparkfun/README.md) / [spar_9e331d](../../navigation/functional_block/connector/uart/sparkfun/spar_9e331d/README.md) | [JP2 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B9 · Uart](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9e331d&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [sparkfun](../../navigation/functional_block/connector/uart/sparkfun/README.md) / [spar_9e331d_b9](../../navigation/functional_block/connector/uart/sparkfun/spar_9e331d_b9/README.md) | JP1 M04SMD (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Potentiometer](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9e331d&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [potentiometer](../../navigation/functional_block/input/potentiometer/README.md) / [sparkfun](../../navigation/functional_block/input/potentiometer/sparkfun/README.md) / [spar_9e331d](../../navigation/functional_block/input/potentiometer/sparkfun/spar_9e331d/README.md) | R3 TRIMPOTSMD (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Debug port](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9e331d&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debug_port](../../navigation/functional_block/programming/debug_port/README.md) / [sparkfun](../../navigation/functional_block/programming/debug_port/sparkfun/README.md) / [spar_9e331d](../../navigation/functional_block/programming/debug_port/sparkfun/spar_9e331d/README.md) | U$2 AVR_SPI_PRG_6PTH (unmatched) |
| [B12 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9e331d&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [sparkfun](../../navigation/functional_block/programming/reset_bias/sparkfun/README.md) / [spar_9e331d](../../navigation/functional_block/programming/reset_bias/sparkfun/spar_9e331d/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9e331d&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_9e331d](../../navigation/functional_block/test/contact/sparkfun/spar_9e331d/README.md) | TP1 RXD (unmatched) |
| [B14 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9e331d&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_9e331d_b14](../../navigation/functional_block/test/contact/sparkfun/spar_9e331d_b14/README.md) | TP2 TXD (unmatched) |
| [B15 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9e331d&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_9e331d_b15](../../navigation/functional_block/test/contact/sparkfun/spar_9e331d_b15/README.md) | TP3 VIN (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1 and JP2 carry UART and VIN. JP3 and JP4 carry the panel bus with RESET driven by PC3. MCU RST is separate at U$2. R3 sets contrast between 5V and VEE.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

15 blocks · 117 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B7) | Control and status | Use the control or status pins · Exposes 5V, A, CS1, CS2, D/I, DB0, DB1 and more · connects to JP4 M10X2SPECIAL / U2 ATMEGA168 |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B8) | UART serial | Connect serial transmit and receive lines · Exposes GND, RXD, TXD, VIN · connects to JP1 M04SMD / U2 ATMEGA168 |
<!-- catalogue-blocks:end -->
