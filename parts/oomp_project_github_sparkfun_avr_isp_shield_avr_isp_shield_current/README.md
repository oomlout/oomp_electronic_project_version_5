# Hardware/AVR_ISP-Shield-v11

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

OOMP matched **10 of 17 eligible references (58.8%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 27 other references. The PCB contains 24 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| LED1, LED2 | 2 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED3 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED4 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R4, R5 | 4 | [`electronic_resistor_0402_330_ohm`](https://oom.lt/electronic_resistor_0402_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0402_100_ohm`](https://oom.lt/electronic_resistor_0402_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC1 | AVR-MEGA-PZIF_SOCKET | DIL28-3-ZIF_SOCKET | No supported OOMP component family could be inferred. |
| J1 | AVR_SPI_PRG_6PTH | 2X3 | No supported OOMP component family could be inferred. |
| Q1 | 8/16/20MHz | RESONATOR-SMD | Component family was inferred, but package size was not. |
| S2 | SWITCH-SPSTSMD | AYZ0202 | No supported OOMP component family could be inferred. |
| S3 | Reset | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| U1 | ARDUINO_SHIELDLABEL | DUEMILANOVE_SHIELD | No supported OOMP component family could be inferred. |
| U$9 | AVR_SPI_PROG | AVR_ICSP | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/AVR_ISP_Shield)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=52b35e) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_avr_isp_shield_avr_isp_shield_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [programming](../../navigation/board_pattern/programming/README.md) / [isp](../../navigation/board_pattern/programming/isp/README.md) / [sparkfun](../../navigation/board_pattern/programming/isp/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="AVR ISP Shield modules">](oomp_normalized/presentation/module_square.svg)

[Indicator](#indicator-blocks) | [Clock](#clock-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Programming](#programming-blocks)

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=52b35e&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0546](../functional_block_indicator_activity/example/example_0546/README.md) | [LED4 BLUE](https://oom.lt/electronic_led_0603_blue) · [R5 330](https://oom.lt/electronic_resistor_0402_330_ohm) |
| [B2 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=52b35e&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0220](../functional_block_indicator_status_power/example/example_0220/README.md) | [LED1 GREEN](https://oom.lt/electronic_led_0603_green) · [R1 330](https://oom.lt/electronic_resistor_0402_330_ohm) |
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=52b35e&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0547](../functional_block_indicator_activity/example/example_0547/README.md) | [LED2 GREEN](https://oom.lt/electronic_led_0603_green) · [R2 330](https://oom.lt/electronic_resistor_0402_330_ohm) |
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=52b35e&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0548](../functional_block_indicator_activity/example/example_0548/README.md) | [LED3 RED](https://oom.lt/electronic_led_0603_red) · [R4 330](https://oom.lt/electronic_resistor_0402_330_ohm) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Three pad](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=52b35e&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [resonator](../../navigation/functional_block/clock/resonator/README.md) / [three_pad](../../navigation/functional_block/clock/resonator/three_pad/README.md) / [example_0004](../functional_block_clock_resonator_three_pad/example/example_0004/README.md) | Q1 8/16/20MHz (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=52b35e&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0662](../functional_block_configuration_strap/example/example_0662/README.md) | SJ1 SOLDERJUMPERNO (unmatched) |
| [B7 · Supply select](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=52b35e&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [supply_select](../../navigation/functional_block/configuration/supply_select/README.md) / [example_0023](../functional_block_configuration_supply_select/example/example_0023/README.md) | S2 SWITCH-SPSTSMD (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Arduino](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=52b35e&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [arduino](../../navigation/functional_block/connector/header/arduino/README.md) / [example_0015](../functional_block_connector_header_arduino/example/example_0015/README.md) | U1 ARDUINO_SHIELDLABEL (unmatched) |
| [B9 · Isp](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=52b35e&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [isp](../../navigation/functional_block/connector/header/isp/README.md) / [example_0006](../functional_block_connector_header_isp/example/example_0006/README.md) | J1 AVR_SPI_PRG_6PTH (unmatched) |
| [B10 · Isp](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=52b35e&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [isp](../../navigation/functional_block/connector/header/isp/README.md) / [example_0007](../functional_block_connector_header_isp/example/example_0007/README.md) | U$9 AVR_SPI_PROG (unmatched) |
| [B11 · Socket](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=52b35e&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [socket](../../navigation/functional_block/connector/socket/README.md) / [example_0003](../functional_block_connector_socket/example/example_0003/README.md) | IC1 AVR-MEGA-PZIF_SOCKET (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=52b35e&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0145](../functional_block_programming_reset/example/example_0145/README.md) | S3 Reset (unmatched) |
| [B13 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=52b35e&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0108](../functional_block_programming_reset_bias/example/example_0108/README.md) | [R6 100](https://oom.lt/electronic_resistor_0402_100_ohm) |
| [B14 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=52b35e&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0109](../functional_block_programming_reset_bias/example/example_0109/README.md) | [R3 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

ZIF socket has shared PB and PC programming lines. PD2 goes to ground and PC5 to VCC. S2 selects supply. Check target variant.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

14 blocks · 102 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U1](oomp_normalized/presentation/functional_blocks.html#B8) | Programmer host | D10 drives SLV_RST. D11 to D13 carry MOSI, MISO and SCK. RX and TX cross to the target. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B9) | ISP target | MISO, MOSI, SCK and SLV_RST share the ZIF target. S2 selects VCC. |
| [U$9](oomp_normalized/presentation/functional_blocks.html#B10) | ISP target | MISO, MOSI, SCK and SLV_RST share the ZIF target. S2 selects VCC. |
<!-- catalogue-blocks:end -->
