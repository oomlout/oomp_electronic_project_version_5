# Hardware/Tiny_Programmer

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sparkfun_tiny_avr_programmer_tiny_programmer_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **13 of 21 eligible references (61.9%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 29 other references. The PCB contains 31 footprints. The last render placed 13 component models. Check model coverage for Q1, SJ2, JP9, D1, JP4, D2, U1, X1, JP3.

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
| U1 | ATTINY84 | SO14 | Check microcontroller revision |
| X1 | USB-A-H | USB-A-H | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Tiny-AVR-Programmer)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b8852d) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_tiny_avr_programmer_tiny_programmer_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [programming](../../navigation/board_pattern/programming/README.md) / [avr](../../navigation/board_pattern/programming/avr/README.md) / [example_0003](../board_pattern_programming_avr/example/example_0003/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Tiny Programmer modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [SPI](../interface_digital_spi/example/example_0329/README.md) · [USB data](../interface_digital_usb/example/example_0268/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0606/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0675/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0678/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0274/README.md) |

**Still to verify** · Check reversed X1 symbol functions against USB-A-H physical pad orientation before reuse.

[Crystal network](#circuit-1) | [Usb filter](#circuit-2) | [Activity](#circuit-3) | [Microcontroller](#circuit-4) | [Strap](#circuit-5) | [Data only header](#circuit-6) | [SPI header](#circuit-7) | [Data only header](#circuit-8) | [SPI header](#circuit-9) | [VCC rail bypass](#circuit-10) | [Debug port](#circuit-11) | [Reset bias](#circuit-12) | [Test contacts](#circuit-13)

<a name="circuit-1"></a>
### Crystal network · Q1 · 16MHz

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Crystal network · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b8852d&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal_network](../../navigation/functional_block/clock/crystal_network/README.md) / [example_0024](../functional_block_clock_crystal_network/example/example_0024/README.md) | Q1 16MHz (unmatched) · [C2 18pF](https://oom.lt/electronic_capacitor_0402_18_pico_farad) · [C4 18pF](https://oom.lt/electronic_capacitor_0402_18_pico_farad) |

<a name="circuit-2"></a>
### Usb filter · X1 · USB-A-H

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Usb filter · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b8852d&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_filter](../../navigation/functional_block/communication/usb_filter/README.md) / [example_0016](../functional_block_communication_usb_filter/example/example_0016/README.md) | X1 USB-A-H (unmatched) · [R1 68](https://oom.lt/electronic_resistor_0402_68_ohm) · [R2 68](https://oom.lt/electronic_resistor_0402_68_ohm) · D1 3.3V (unmatched) · D2 3.3V (unmatched) · [R3 1.5K](https://oom.lt/electronic_resistor_0402_1500_ohm) |

<a name="circuit-3"></a>
### Activity · LED1 · Yellow

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Activity · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b8852d&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0814](../functional_block_indicator_activity/example/example_0814/README.md) | [LED1 Yellow](https://oom.lt/electronic_led_0603_yellow) · [R5 330](https://oom.lt/electronic_resistor_0402_330_ohm) |

<a name="circuit-4"></a>
### Microcontroller · U1 · ATTINY84

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Microcontroller · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b8852d&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [attiny84](../../navigation/functional_block/controller/microcontroller/attiny84/README.md) / [example_0008](../functional_block_controller_microcontroller_attiny84/example/example_0008/README.md)<br>↳ Local bypass · C3 10uF · VCC to GND | [U1 ATTINY84](https://oom.lt/electronic_ic_microcontroller_avr_8_bit_soic_14_microchip_attiny84a_ssu) (candidate) · [C3 10uF](https://oom.lt/electronic_capacitor_0402_10_micro_farad) |

<a name="circuit-5"></a>
### Strap · NC · SOLDERJUMPERNO

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Strap · SJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b8852d&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0913](../functional_block_configuration_strap/example/example_0913/README.md) | SJ2 NC (unmatched) |
| [B6 · Strap · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b8852d&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0914](../functional_block_configuration_strap/example/example_0914/README.md) | SJ1 SOLDERJUMPERNO (unmatched) |

<a name="circuit-6"></a>
### Data only header · JP1 · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Data only header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b8852d&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2583](../functional_block_connector_header/example/example_2583/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP1 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-7"></a>
### SPI header · JP2 · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B8 · SPI header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b8852d&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2585](../functional_block_connector_header/example/example_2585/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | [JP2 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-8"></a>
### Data only header · JP3 · 4 pads

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Data only header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b8852d&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2586](../functional_block_connector_header/example/example_2586/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | JP3 M04SMD_STRAIGHT_COMBO (unmatched) |

<a name="circuit-9"></a>
### SPI header · JP4 · 4 pads

| Circuit and taxonomy | Components |
|---|---|
| [B10 · SPI header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b8852d&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2584](../functional_block_connector_header/example/example_2584/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) | JP4 M04SMD_STRAIGHT_COMBO (unmatched) |

<a name="circuit-10"></a>
### VCC rail bypass · C1 · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B11 · VCC rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b8852d&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1288](../functional_block_power_supply_bypass/example/example_1288/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-11"></a>
### Debug port · AVR_SPI_PRG_6PTH · M06SIP

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Debug port · JP9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b8852d&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debug_port](../../navigation/functional_block/programming/debug_port/README.md) / [example_0047](../functional_block_programming_debug_port/example/example_0047/README.md) | JP9 AVR_SPI_PRG_6PTH (unmatched) |
| [B13 · Debug port · JP12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b8852d&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debug_port](../../navigation/functional_block/programming/debug_port/README.md) / [example_0048](../functional_block_programming_debug_port/example/example_0048/README.md)<br>JP12 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | [JP12 M06SIP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-12"></a>
### Reset bias · R4 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Reset bias · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b8852d&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0151](../functional_block_programming_reset_bias/example/example_0151/README.md) | [R4 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |

<a name="circuit-13"></a>
### Test contacts · TP1 · TEST-POINT3

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b8852d&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1007](../functional_block_test_contact/example/example_1007/README.md) | TP1 TEST-POINT3 (unmatched) |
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
