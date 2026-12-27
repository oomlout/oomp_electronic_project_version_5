# Hardware/LilyPad_Arduino_SimpleSnap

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

OOMP matched **11 of 30 eligible references (36.7%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 37 other references. The PCB contains 45 footprints. Assembly placement coverage is unavailable.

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
| BAT1 | BATTERY110-TABS | LIPO-110-TABS | No supported OOMP component family could be inferred. |
| C2 | 47uF | EIA3528 | Component family was inferred, but package size was not. |
| JP2 | ARDUINO_SERIAL_PROGRAMSMD | 1X06-SMD | PCB pad count or mounting type conflicts with the inferred part. |
| JP3 | M01SNAP-FEMALE_LARGE | SNAP-FEMALE | No supported OOMP component family could be inferred. |
| JP4 | M01SNAP-FEMALE_LARGE | SNAP-FEMALE | No supported OOMP component family could be inferred. |
| JP5 | M01SNAP-FEMALE_LARGE | SNAP-FEMALE | No supported OOMP component family could be inferred. |
| JP6 | M01SNAP-FEMALE_LARGE | SNAP-FEMALE | No supported OOMP component family could be inferred. |
| JP7 | M01SNAP-FEMALE_LARGE | SNAP-FEMALE | No supported OOMP component family could be inferred. |
| JP8 | M01SNAP-FEMALE_LARGE | SNAP-FEMALE | No supported OOMP component family could be inferred. |
| JP9 | M01SNAP-FEMALE_LARGE | SNAP-FEMALE | No supported OOMP component family could be inferred. |
| JP10 | M01SNAP-FEMALE_LARGE | SNAP-FEMALE | No supported OOMP component family could be inferred. |
| JP11 | M01SNAP-FEMALE_LARGE | SNAP-FEMALE | No supported OOMP component family could be inferred. |
| JP12 | M01SNAP-FEMALE_LARGE | SNAP-FEMALE | No supported OOMP component family could be inferred. |
| JP13 | M01SNAP-FEMALE_LARGE | SNAP-FEMALE | No supported OOMP component family could be inferred. |
| S2 | On/Off | AYZ0202 | No supported OOMP component family could be inferred. |
| S3 | Reset | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| U1 | ATMEGA328 | TQFP32-08 | No supported OOMP component family could be inferred. |
| U2 | MCP73831 | SOT23-5 | No supported OOMP component family could be inferred. |
| Y1 | 8MHz | RESONATOR-SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/LilyPad_Arduino_SimpleSnap)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_lily_pad_arduino_simple_snap_lily_pad_arduino_simple_snap_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [wearable](../../navigation/board_pattern/mcu_breakout/wearable/README.md) / [sparkfun](../../navigation/board_pattern/mcu_breakout/wearable/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Lily Pad Arduino Simple Snap modules">](oomp_normalized/presentation/module_square.svg)

[Programming](#programming-blocks) | [Battery](#battery-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Analog](#analog-blocks) | [Clock](#clock-blocks) | [Connector](#connector-blocks) | [Power supply](#power-supply-blocks) | [Test](#test-blocks)

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [sparkfun](../../navigation/functional_block/programming/reset/sparkfun/README.md) / [spar_079796](../../navigation/functional_block/programming/reset/sparkfun/spar_079796/README.md) | S3 Reset (unmatched) · [R3 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

### Battery blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · LiPo charger](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [mcp73831](../../navigation/functional_block/battery/charger/mcp73831/README.md) / [sparkfun](../../navigation/functional_block/battery/charger/mcp73831/sparkfun/README.md) / [spar_079796](../../navigation/functional_block/battery/charger/mcp73831/sparkfun/spar_079796/README.md) | U2 MCP73831 (unmatched) · [R2 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B7 · Holder](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [holder](../../navigation/functional_block/battery/holder/README.md) / [sparkfun](../../navigation/functional_block/battery/holder/sparkfun/README.md) / [spar_079796](../../navigation/functional_block/battery/holder/sparkfun/spar_079796/README.md) | BAT1 BATTERY110-TABS (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_079796](../../navigation/functional_block/indicator/activity/sparkfun/spar_079796/README.md) | [D2 Status](https://oom.lt/electronic_led_0603) · [R1 330](https://oom.lt/electronic_resistor_0402_330_ohm) |
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_079796_b4](../../navigation/functional_block/indicator/activity/sparkfun/spar_079796_b4/README.md) | [D4 Yellow](https://oom.lt/electronic_led_0603_yellow) · [R9 330](https://oom.lt/electronic_resistor_0402_330_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · ATMEGA328](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega328](../../navigation/functional_block/controller/microcontroller/atmega328/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/atmega328/sparkfun/README.md) / [spar_079796](../../navigation/functional_block/controller/microcontroller/atmega328/sparkfun/spar_079796/README.md) | U1 ATMEGA328 (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C3 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_683280](../../navigation/functional_block/analog/capacitor/sparkfun/spar_683280/README.md) | [C10 4.7uF](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Resonator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [resonator](../../navigation/functional_block/clock/resonator/README.md) / [sparkfun](../../navigation/functional_block/clock/resonator/sparkfun/README.md) / [spar_079796](../../navigation/functional_block/clock/resonator/sparkfun/spar_079796/README.md) | Y1 8MHz (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_079796](../../navigation/functional_block/connector/contact/sparkfun/spar_079796/README.md) | JP10 M01SNAP-FEMALE_LARGE (unmatched) |
| [B10 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_079796_b10](../../navigation/functional_block/connector/contact/sparkfun/spar_079796_b10/README.md) | JP11 M01SNAP-FEMALE_LARGE (unmatched) |
| [B11 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_079796_b11](../../navigation/functional_block/connector/contact/sparkfun/spar_079796_b11/README.md) | JP12 M01SNAP-FEMALE_LARGE (unmatched) |
| [B12 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_079796_b12](../../navigation/functional_block/connector/contact/sparkfun/spar_079796_b12/README.md) | JP13 M01SNAP-FEMALE_LARGE (unmatched) |
| [B13 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_079796_b13](../../navigation/functional_block/connector/contact/sparkfun/spar_079796_b13/README.md) | JP3 M01SNAP-FEMALE_LARGE (unmatched) |
| [B14 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_079796_b14](../../navigation/functional_block/connector/contact/sparkfun/spar_079796_b14/README.md) | JP4 M01SNAP-FEMALE_LARGE (unmatched) |
| [B15 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_079796_b15](../../navigation/functional_block/connector/contact/sparkfun/spar_079796_b15/README.md) | JP5 M01SNAP-FEMALE_LARGE (unmatched) |
| [B16 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_079796_b16](../../navigation/functional_block/connector/contact/sparkfun/spar_079796_b16/README.md) | JP6 M01SNAP-FEMALE_LARGE (unmatched) |
| [B17 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_079796_b17](../../navigation/functional_block/connector/contact/sparkfun/spar_079796_b17/README.md) | JP7 M01SNAP-FEMALE_LARGE (unmatched) |
| [B18 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_079796_b18](../../navigation/functional_block/connector/contact/sparkfun/spar_079796_b18/README.md) | JP8 M01SNAP-FEMALE_LARGE (unmatched) |
| [B19 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_079796_b19](../../navigation/functional_block/connector/contact/sparkfun/spar_079796_b19/README.md) | JP9 M01SNAP-FEMALE_LARGE (unmatched) |
| [B20 · Uart](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [sparkfun](../../navigation/functional_block/connector/uart/sparkfun/README.md) / [spar_079796](../../navigation/functional_block/connector/uart/sparkfun/spar_079796/README.md) | JP2 ARDUINO_SERIAL_PROGRAMSMD (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_079796](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_079796/README.md) | [C9 4.7uF](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) |
| [B22 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_079796_b22](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_079796_b22/README.md) | C2 47uF (unmatched) |
| [B23 · Rail selector](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [rail_selector](../../navigation/functional_block/power_supply/rail_selector/README.md) / [sparkfun](../../navigation/functional_block/power_supply/rail_selector/sparkfun/README.md) / [spar_079796](../../navigation/functional_block/power_supply/rail_selector/sparkfun/spar_079796/README.md) | S2 On/Off (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_079796](../../navigation/functional_block/test/contact/sparkfun/spar_079796/README.md) | PP-GND0 TEST-POINT3X5 (unmatched) |
| [B25 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_079796_b25](../../navigation/functional_block/test/contact/sparkfun/spar_079796_b25/README.md) | PP-MISO0 TEST-POINT3X5 (unmatched) |
| [B26 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_079796_b26](../../navigation/functional_block/test/contact/sparkfun/spar_079796_b26/README.md) | PP-MOSI0 TEST-POINT3X5 (unmatched) |
| [B27 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_079796_b27](../../navigation/functional_block/test/contact/sparkfun/spar_079796_b27/README.md) | PP-RST0 TEST-POINT3X5 (unmatched) |
| [B28 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_079796_b28](../../navigation/functional_block/test/contact/sparkfun/spar_079796_b28/README.md) | PP-SCK0 TEST-POINT3X5 (unmatched) |
| [B29 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_40cc16](../../navigation/functional_block/test/contact/sparkfun/spar_40cc16/README.md) | PP-VCC0 TEST-POINT3X5 (unmatched) |
| [B30 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_079796_b30](../../navigation/functional_block/test/contact/sparkfun/spar_079796_b30/README.md) | TP-DTR0 TEST-POINT3X5 (unmatched) |
| [B31 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_079796_b31](../../navigation/functional_block/test/contact/sparkfun/spar_079796_b31/README.md) | TP-FTDI_VCC0 TEST-POINT3X5 (unmatched) |
| [B32 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_079796_b32](../../navigation/functional_block/test/contact/sparkfun/spar_079796_b32/README.md) | TP-RX0 TEST-POINT3X5 (unmatched) |
| [B33 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_079796_b33](../../navigation/functional_block/test/contact/sparkfun/spar_079796_b33/README.md) | TP-TX0 TEST-POINT3X5 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP2 carries UART, FTDI_VCC and DTR reset. D11, D12 and D13 serve SPI programming. S2 selects the battery or FTDI rail. JP3 to JP13 expose four analog and five digital signals plus the supply pair.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

33 blocks · 101 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
