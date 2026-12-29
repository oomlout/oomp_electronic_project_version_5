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

OOMP matched **12 of 30 eligible references (40.0%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 37 other references. The PCB contains 45 footprints. Assembly placement coverage is unavailable.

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
| S2 | 1 | [`electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl`](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl) | AYZ0202 contact map consistent, nominal geometry. Representative family only. | awaiting render |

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

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu](../../navigation/board_pattern/mcu/README.md) / [avr](../../navigation/board_pattern/mcu/avr/README.md) / [example_0002](../board_pattern_mcu_avr/example/example_0002/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Lily Pad Arduino Simple Snap modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [UART](../interface_digital_uart/example/example_0014/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0020/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0025/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0021/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0010/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0007/README.md) |

[Reset](#circuit-1) | [Charger](#circuit-2) | [Activity](#circuit-3) | [Microcontroller](#circuit-4) | [Capacitor](#circuit-5) | [Holder](#circuit-6) | [Resonator](#circuit-7) | [Contact](#circuit-8) | [Uart](#circuit-9) | [FTDI_VCC rail bypass](#circuit-10) | [VCC rail bypass](#circuit-11) | [Rail selector](#circuit-12) | [Test contacts](#circuit-13)

<a name="circuit-1"></a>
### Reset · S3 · Reset

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reset · S3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0106](../functional_block_programming_reset/example/example_0106/README.md) | S3 Reset (unmatched) · [R3 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-2"></a>
### Charger · U2 · MCP73831

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Charger · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [mcp73831](../../navigation/functional_block/battery/charger/mcp73831/README.md) / [example_0036](../functional_block_battery_charger_mcp73831/example/example_0036/README.md) | U2 MCP73831 (unmatched) · [R2 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |

<a name="circuit-3"></a>
### Activity · Status · Yellow

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Activity · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0362](../functional_block_indicator_activity/example/example_0362/README.md) | [D2 Status](https://oom.lt/electronic_led_0603) · [R1 330](https://oom.lt/electronic_resistor_0402_330_ohm) |
| [B4 · Activity · D4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0363](../functional_block_indicator_activity/example/example_0363/README.md) | [D4 Yellow](https://oom.lt/electronic_led_0603_yellow) · [R9 330](https://oom.lt/electronic_resistor_0402_330_ohm) |

<a name="circuit-4"></a>
### Microcontroller · U1 · ATMEGA328

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Microcontroller · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega328](../../navigation/functional_block/controller/microcontroller/atmega328/README.md) / [example_0011](../functional_block_controller_microcontroller_atmega328/example/example_0011/README.md)<br>↳ Local bypass · C1 0.1uF · VCC to GND<br>↳ Local bypass · C3 1.0uF · VCC to GND | U1 ATMEGA328 (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C3 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |

<a name="circuit-5"></a>
### Capacitor · C10 · 4.7uF

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Capacitor · C10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1155](../functional_block_analog_capacitor/example/example_1155/README.md) | [C10 4.7uF](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) |

<a name="circuit-6"></a>
### Holder · BAT1 · BATTERY110-TABS

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Holder · BAT1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [holder](../../navigation/functional_block/battery/holder/README.md) / [example_0001](../functional_block_battery_holder/example/example_0001/README.md) | BAT1 BATTERY110-TABS (unmatched) |

<a name="circuit-7"></a>
### Resonator · Y1 · 8MHz

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Resonator · Y1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [resonator](../../navigation/functional_block/clock/resonator/README.md) / [example_0019](../functional_block_clock_resonator/example/example_0019/README.md) | Y1 8MHz (unmatched) |

<a name="circuit-8"></a>
### Contact · 11 × M01SNAP-FEMALE_LARGE

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Contact · JP10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0103](../functional_block_connector_contact/example/example_0103/README.md) | JP10 M01SNAP-FEMALE_LARGE (unmatched) |
| [B10 · Contact · JP11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0104](../functional_block_connector_contact/example/example_0104/README.md) | JP11 M01SNAP-FEMALE_LARGE (unmatched) |
| [B11 · Contact · JP12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0105](../functional_block_connector_contact/example/example_0105/README.md) | JP12 M01SNAP-FEMALE_LARGE (unmatched) |
| [B12 · Contact · JP13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0106](../functional_block_connector_contact/example/example_0106/README.md) | JP13 M01SNAP-FEMALE_LARGE (unmatched) |
| [B13 · Contact · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0107](../functional_block_connector_contact/example/example_0107/README.md) | JP3 M01SNAP-FEMALE_LARGE (unmatched) |
| [B14 · Contact · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0108](../functional_block_connector_contact/example/example_0108/README.md) | JP4 M01SNAP-FEMALE_LARGE (unmatched) |
| [B15 · Contact · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0109](../functional_block_connector_contact/example/example_0109/README.md) | JP5 M01SNAP-FEMALE_LARGE (unmatched) |
| [B16 · Contact · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0110](../functional_block_connector_contact/example/example_0110/README.md) | JP6 M01SNAP-FEMALE_LARGE (unmatched) |
| [B17 · Contact · JP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0111](../functional_block_connector_contact/example/example_0111/README.md) | JP7 M01SNAP-FEMALE_LARGE (unmatched) |
| [B18 · Contact · JP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0112](../functional_block_connector_contact/example/example_0112/README.md) | JP8 M01SNAP-FEMALE_LARGE (unmatched) |
| [B19 · Contact · JP9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0113](../functional_block_connector_contact/example/example_0113/README.md) | JP9 M01SNAP-FEMALE_LARGE (unmatched) |

<a name="circuit-9"></a>
### Uart · JP2 · ARDUINO_SERIAL_PROGRAMSMD

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Uart · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [example_0007](../functional_block_connector_uart/example/example_0007/README.md) | JP2 ARDUINO_SERIAL_PROGRAMSMD (unmatched) |

<a name="circuit-10"></a>
### FTDI_VCC rail bypass · C9 · 4.7uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B21 · FTDI_VCC rail bypass · C9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0935](../functional_block_power_supply_bypass/example/example_0935/README.md) | [C9 4.7uF](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) |

<a name="circuit-11"></a>
### VCC rail bypass · C2 · 47uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B22 · VCC rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0936](../functional_block_power_supply_bypass/example/example_0936/README.md) | C2 47uF (unmatched) |

<a name="circuit-12"></a>
### Rail selector · S2 · On/Off

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Rail selector · S2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [rail_selector](../../navigation/functional_block/power_supply/rail_selector/README.md) / [example_0007](../functional_block_power_supply_rail_selector/example/example_0007/README.md) | [S2 On/Off](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl) |

<a name="circuit-13"></a>
### Test contacts · 10 × TEST-POINT3X5

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Test contacts · PP-GND0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0497](../functional_block_test_contact/example/example_0497/README.md) | PP-GND0 TEST-POINT3X5 (unmatched) |
| [B25 · Test contacts · PP-MISO0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0498](../functional_block_test_contact/example/example_0498/README.md) | PP-MISO0 TEST-POINT3X5 (unmatched) |
| [B26 · Test contacts · PP-MOSI0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0499](../functional_block_test_contact/example/example_0499/README.md) | PP-MOSI0 TEST-POINT3X5 (unmatched) |
| [B27 · Test contacts · PP-RST0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0500](../functional_block_test_contact/example/example_0500/README.md) | PP-RST0 TEST-POINT3X5 (unmatched) |
| [B28 · Test contacts · PP-SCK0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0501](../functional_block_test_contact/example/example_0501/README.md) | PP-SCK0 TEST-POINT3X5 (unmatched) |
| [B29 · Test contacts · PP-VCC0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0688](../functional_block_test_contact/example/example_0688/README.md) | PP-VCC0 TEST-POINT3X5 (unmatched) |
| [B30 · Test contacts · TP-DTR0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0502](../functional_block_test_contact/example/example_0502/README.md) | TP-DTR0 TEST-POINT3X5 (unmatched) |
| [B31 · Test contacts · TP-FTDI_VCC0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0503](../functional_block_test_contact/example/example_0503/README.md) | TP-FTDI_VCC0 TEST-POINT3X5 (unmatched) |
| [B32 · Test contacts · TP-RX0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0504](../functional_block_test_contact/example/example_0504/README.md) | TP-RX0 TEST-POINT3X5 (unmatched) |
| [B33 · Test contacts · TP-TX0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0505](../functional_block_test_contact/example/example_0505/README.md) | TP-TX0 TEST-POINT3X5 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP2 carries UART, FTDI_VCC and DTR reset. D11, D12 and D13 serve SPI programming. S2 selects the battery or FTDI rail. JP3 to JP13 expose four analog and five digital signals plus the supply pair.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

33 blocks · 101 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
