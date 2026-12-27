# Hardware/LilyPad-Simple-v25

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

OOMP matched **11 of 19 eligible references (57.9%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 41 other references. The PCB contains 38 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C4 | 2 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C9, C10 | 2 | [`electronic_capacitor_0402_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D4 | 1 | [`electronic_led_0603_yellow`](https://oom.lt/electronic_led_0603_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R9 | 2 | [`electronic_resistor_0402_330_ohm`](https://oom.lt/electronic_resistor_0402_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3 | 2 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C2 | 47uF | EIA3528 | Component family was inferred, but package size was not. |
| JP1 | LiPo | JST-2-SMD | No supported OOMP component family could be inferred. |
| JP2 | ARDUINO_SERIAL_PROGRAMSMD | 1X06-SMD | PCB pad count or mounting type conflicts with the inferred part. |
| S2 | On/Off | AYZ0202 | No supported OOMP component family could be inferred. |
| S3 | Reset | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| U1 | ATMEGA328 | TQFP32-08 | No supported OOMP component family could be inferred. |
| U2 | MCP73831 | SOT23-5 | No supported OOMP component family could be inferred. |
| Y1 | 8MHz | RESONATOR-SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/LilyPad_Arduino_Simple)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=292920) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_lily_pad_arduino_simple_lily_pad_simple_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [wearable](../../navigation/board_pattern/mcu_breakout/wearable/README.md) / [sparkfun](../../navigation/board_pattern/mcu_breakout/wearable/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Lily Pad Simple modules">](oomp_normalized/presentation/module_square.svg)

[Programming](#programming-blocks) | [Battery](#battery-blocks) | [Connector](#connector-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Analog](#analog-blocks) | [Clock](#clock-blocks) | [Power supply](#power-supply-blocks) | [Test](#test-blocks)

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=292920&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [sparkfun](../../navigation/functional_block/programming/reset/sparkfun/README.md) / [spar_079796](../../navigation/functional_block/programming/reset/sparkfun/spar_079796/README.md) | S3 Reset (unmatched) · [R3 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

### Battery blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · LiPo charger](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=292920&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [mcp73831](../../navigation/functional_block/battery/charger/mcp73831/README.md) / [sparkfun](../../navigation/functional_block/battery/charger/mcp73831/sparkfun/README.md) / [spar_079796](../../navigation/functional_block/battery/charger/mcp73831/sparkfun/spar_079796/README.md) | U2 MCP73831 (unmatched) · [R2 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Sew tabs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=292920&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [sew_tab](../../navigation/functional_block/connector/sew_tab/README.md) / [sparkfun](../../navigation/functional_block/connector/sew_tab/sparkfun/README.md) / [spar_292920](../../navigation/functional_block/connector/sew_tab/sparkfun/spar_292920/README.md) | A2/16 SEWTAP9 (unmatched) · A3/17 SEWTAP9 (unmatched) · A4/18 SEWTAP9 (unmatched) · A5/19 SEWTAP9 (unmatched) · U$35 SEWTAP9 (unmatched) · U$37 SEWTAP9 (unmatched) · U$39 SEWTAP9 (unmatched) · U$4 SEWTAP9 (unmatched) · U$41 SEWTAP9 (unmatched) · U$43 SEWTAP9 (unmatched) · U$45 SEWTAP9 (unmatched) |
| [B9 · Battery](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=292920&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [sparkfun](../../navigation/functional_block/connector/battery/sparkfun/README.md) / [spar_292920](../../navigation/functional_block/connector/battery/sparkfun/spar_292920/README.md) | JP1 LiPo (unmatched) |
| [B10 · Uart](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=292920&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [sparkfun](../../navigation/functional_block/connector/uart/sparkfun/README.md) / [spar_079796](../../navigation/functional_block/connector/uart/sparkfun/spar_079796/README.md) | JP2 ARDUINO_SERIAL_PROGRAMSMD (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=292920&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_079796](../../navigation/functional_block/indicator/activity/sparkfun/spar_079796/README.md) | [D2 Status](https://oom.lt/electronic_led_0603) · [R1 330](https://oom.lt/electronic_resistor_0402_330_ohm) |
| [B5 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=292920&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_079796_b4](../../navigation/functional_block/indicator/activity/sparkfun/spar_079796_b4/README.md) | [D4 Yellow](https://oom.lt/electronic_led_0603_yellow) · [R9 330](https://oom.lt/electronic_resistor_0402_330_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · ATMEGA328](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=292920&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega328](../../navigation/functional_block/controller/microcontroller/atmega328/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/atmega328/sparkfun/README.md) / [spar_079796](../../navigation/functional_block/controller/microcontroller/atmega328/sparkfun/spar_079796/README.md) | U1 ATMEGA328 (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C3 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=292920&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_683280](../../navigation/functional_block/analog/capacitor/sparkfun/spar_683280/README.md) | [C10 4.7uF](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Resonator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=292920&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [resonator](../../navigation/functional_block/clock/resonator/README.md) / [sparkfun](../../navigation/functional_block/clock/resonator/sparkfun/README.md) / [spar_079796](../../navigation/functional_block/clock/resonator/sparkfun/spar_079796/README.md) | Y1 8MHz (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=292920&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_079796](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_079796/README.md) | [C9 4.7uF](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) |
| [B12 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=292920&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_079796_b22](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_079796_b22/README.md) | C2 47uF (unmatched) |
| [B13 · Rail selector](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=292920&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [rail_selector](../../navigation/functional_block/power_supply/rail_selector/README.md) / [sparkfun](../../navigation/functional_block/power_supply/rail_selector/sparkfun/README.md) / [spar_079796](../../navigation/functional_block/power_supply/rail_selector/sparkfun/spar_079796/README.md) | S2 On/Off (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=292920&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_079796_b25](../../navigation/functional_block/test/contact/sparkfun/spar_079796_b25/README.md) | PP-MISO0 TEST-POINT3X5 (unmatched) |
| [B15 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=292920&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_079796_b27](../../navigation/functional_block/test/contact/sparkfun/spar_079796_b27/README.md) | PP-RST0 TEST-POINT3X5 (unmatched) |
| [B16 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=292920&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_079796_b28](../../navigation/functional_block/test/contact/sparkfun/spar_079796_b28/README.md) | PP-SCK0 TEST-POINT3X5 (unmatched) |
| [B17 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=292920&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_079796_b30](../../navigation/functional_block/test/contact/sparkfun/spar_079796_b30/README.md) | TP-DTR0 TEST-POINT3X5 (unmatched) |
| [B18 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=292920&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_079796_b31](../../navigation/functional_block/test/contact/sparkfun/spar_079796_b31/README.md) | TP-FTDI_VCC0 TEST-POINT3X5 (unmatched) |
| [B19 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=292920&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_079796_b32](../../navigation/functional_block/test/contact/sparkfun/spar_079796_b32/README.md) | TP-RX0 TEST-POINT3X5 (unmatched) |
| [B20 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=292920&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_079796_b33](../../navigation/functional_block/test/contact/sparkfun/spar_079796_b33/README.md) | TP-TX0 TEST-POINT3X5 (unmatched) |
| [B21 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=292920&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_292920](../../navigation/functional_block/test/contact/sparkfun/spar_292920/README.md) | TP-VBATT0 TEST-POINT3X5 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP2 carries UART, FTDI_VCC and DTR reset. D11, D12 and D13 serve SPI programming. S2 selects the battery or FTDI rail. Sew tabs expose four analog and five digital signals plus the supply pair.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

21 blocks · 99 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
