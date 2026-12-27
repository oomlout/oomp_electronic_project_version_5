# Hardware/Tiny_Programmer

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_tiny_avr_programmer_tiny_programmer_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **13 of 22 eligible references (59.1%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 28 other references. The PCB contains 31 footprints. The last render placed 13 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C4 | 2 | [`electronic_capacitor_0402_18_pico_farad`](https://oom.lt/electronic_capacitor_0402_18_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3 | 1 | [`electronic_capacitor_0402_10_micro_farad`](https://oom.lt/electronic_capacitor_0402_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP12 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED1 | 1 | [`electronic_led_0603_yellow`](https://oom.lt/electronic_led_0603_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2 | 2 | [`electronic_resistor_0402_68_ohm`](https://oom.lt/electronic_resistor_0402_68_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3 | 1 | [`electronic_resistor_0402_1500_ohm`](https://oom.lt/electronic_resistor_0402_1500_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4 | 1 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5 | 1 | [`electronic_resistor_0402_330_ohm`](https://oom.lt/electronic_resistor_0402_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | 3.3V | SOD-323 | Component family was inferred, but package size was not. |
| D2 | 3.3V | SOD-323 | Component family was inferred, but package size was not. |
| JP3 | M04SMD_STRAIGHT_COMBO | 1X04_SMD_STRAIGHT_COMBO | PCB pad count or mounting type conflicts with the inferred part. |
| JP4 | M04SMD_STRAIGHT_COMBO | 1X04_SMD_STRAIGHT_COMBO | PCB pad count or mounting type conflicts with the inferred part. |
| JP9 | AVR_SPI_PRG_6PTH | 2X3 | No supported OOMP component family could be inferred. |
| Q1 | 16MHz | CRYSTAL-SMD-5X3 | Component family was inferred, but package size was not. |
| SJ2 | NC | SJ_2S | No supported OOMP component family could be inferred. |
| U1 | ATTINY84 | SO14 | No supported OOMP component family could be inferred. |
| X1 | USB-A-H | USB-A-H | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Tiny-AVR-Programmer)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b8852d) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_tiny_avr_programmer_tiny_programmer_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [programmer](../../navigation/board_pattern/programmer/README.md) / [avr](../../navigation/board_pattern/programmer/avr/README.md) / [sparkfun](../../navigation/board_pattern/programmer/avr/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Tiny Programmer modules">](oomp_normalized/presentation/module_square.svg)

[Clock](#clock-blocks) | [Communication](#communication-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Power supply](#power-supply-blocks) | [Programming](#programming-blocks) | [Test](#test-blocks)

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Crystal network](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b8852d&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal_network](../../navigation/functional_block/clock/crystal_network/README.md) / [sparkfun](../../navigation/functional_block/clock/crystal_network/sparkfun/README.md) / [spar_b8852d](../../navigation/functional_block/clock/crystal_network/sparkfun/spar_b8852d/README.md) | Q1 16MHz (unmatched) · [C2 18pF](https://oom.lt/electronic_capacitor_0402_18_pico_farad) · [C4 18pF](https://oom.lt/electronic_capacitor_0402_18_pico_farad) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Usb filter](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b8852d&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_filter](../../navigation/functional_block/communication/usb_filter/README.md) / [sparkfun](../../navigation/functional_block/communication/usb_filter/sparkfun/README.md) / [spar_b8852d](../../navigation/functional_block/communication/usb_filter/sparkfun/spar_b8852d/README.md) | X1 USB-A-H (unmatched) · [R1 68](https://oom.lt/electronic_resistor_0402_68_ohm) · [R2 68](https://oom.lt/electronic_resistor_0402_68_ohm) · [D1 3.3V](https://oom.lt/electronic_diode_zener_sod_323) (candidate) · [D2 3.3V](https://oom.lt/electronic_diode_zener_sod_323) (candidate) · [R3 1.5K](https://oom.lt/electronic_resistor_0402_1500_ohm) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b8852d&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_b8852d](../../navigation/functional_block/indicator/activity/sparkfun/spar_b8852d/README.md) | [LED1 Yellow](https://oom.lt/electronic_led_0603_yellow) · [R5 330](https://oom.lt/electronic_resistor_0402_330_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · ATTINY84](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b8852d&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [attiny84](../../navigation/functional_block/controller/microcontroller/attiny84/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/attiny84/sparkfun/README.md) / [spar_b8852d](../../navigation/functional_block/controller/microcontroller/attiny84/sparkfun/spar_b8852d/README.md) | U1 ATTINY84 (unmatched) · [C3 10uF](https://oom.lt/electronic_capacitor_0402_10_micro_farad) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b8852d&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_b8852d](../../navigation/functional_block/configuration/strap/sparkfun/spar_b8852d/README.md) | SJ2 NC (unmatched) |
| [B6 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b8852d&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_b8852d_b6](../../navigation/functional_block/configuration/strap/sparkfun/spar_b8852d_b6/README.md) | SJ1 SOLDERJUMPERNO (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Control and status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b8852d&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_b8852d](../../navigation/functional_block/connector/header/sparkfun/spar_b8852d/README.md) | [JP1 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B8 · SPI access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b8852d&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_b8852d_b8](../../navigation/functional_block/connector/header/sparkfun/spar_b8852d_b8/README.md) | [JP2 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B9 · Control and status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b8852d&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_b8852d_b9](../../navigation/functional_block/connector/header/sparkfun/spar_b8852d_b9/README.md) | JP3 M04SMD_STRAIGHT_COMBO (unmatched) |
| [B10 · SPI access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b8852d&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_b8852d_b10](../../navigation/functional_block/connector/header/sparkfun/spar_b8852d_b10/README.md) | JP4 M04SMD_STRAIGHT_COMBO (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b8852d&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_b8852d](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_b8852d/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Debug port](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b8852d&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debug_port](../../navigation/functional_block/programming/debug_port/README.md) / [sparkfun](../../navigation/functional_block/programming/debug_port/sparkfun/README.md) / [spar_b8852d](../../navigation/functional_block/programming/debug_port/sparkfun/spar_b8852d/README.md) | JP9 AVR_SPI_PRG_6PTH (unmatched) |
| [B13 · Debug port](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b8852d&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debug_port](../../navigation/functional_block/programming/debug_port/README.md) / [sparkfun](../../navigation/functional_block/programming/debug_port/sparkfun/README.md) / [spar_b8852d_b13](../../navigation/functional_block/programming/debug_port/sparkfun/spar_b8852d_b13/README.md) | [JP12 M06SIP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B14 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b8852d&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [sparkfun](../../navigation/functional_block/programming/reset_bias/sparkfun/README.md) / [spar_b8852d](../../navigation/functional_block/programming/reset_bias/sparkfun/spar_b8852d/README.md) | [R4 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b8852d&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_b8852d](../../navigation/functional_block/test/contact/sparkfun/spar_b8852d/README.md) | TP1 TEST-POINT3 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP9 and JP12 carry target RST. SJ2 separates target power and SJ1 links RESET to RST. X1 maps symbol VBUS to GND pad, GND to VBUS pad and exchanges data signs.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

15 blocks · 77 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Check reversed X1 symbol functions against USB-A-H physical pad orientation before reuse.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B7) | Control and status | Use the control or status pins · Exposes 2, 3, GND, RST · connects to JP9 AVR_SPI_PRG_6PTH / JP12 M06SIP |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B8) | SPI access | Access the synchronous serial bus · Exposes MISO, MOSI, SCK, VCC · connects to JP9 AVR_SPI_PRG_6PTH / JP12 M06SIP |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B9) | Control and status | Use the control or status pins · Exposes 2, 3, GND, RST · connects to JP9 AVR_SPI_PRG_6PTH / JP12 M06SIP |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B10) | SPI access | Access the synchronous serial bus · Exposes MISO, MOSI, SCK, VCC · connects to JP9 AVR_SPI_PRG_6PTH / JP12 M06SIP |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B13) | SPI access | Access the synchronous serial bus · Exposes GND, MISO, MOSI, RST, SCK, VCC · connects to JP9 AVR_SPI_PRG_6PTH / U1 ATTINY84 |
<!-- catalogue-blocks:end -->
