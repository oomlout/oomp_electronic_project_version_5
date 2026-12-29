# Hardware/LilyPad-Dev-Simple-v12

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

OOMP matched **20 of 28 eligible references (71.4%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 134 other references. The PCB contains 139 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C4 | 2 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C9, C10 | 2 | [`electronic_capacitor_0402_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D4 | 1 | [`electronic_led_0603_yellow`](https://oom.lt/electronic_led_0603_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED0, LED1, LED2, LED3 | 4 | [`electronic_led_1206_white`](https://oom.lt/electronic_led_1206_white) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R12 | 2 | [`electronic_resistor_0402_330_ohm`](https://oom.lt/electronic_resistor_0402_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R13 | 2 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7, R8, R9, R10 | 4 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| S1 | 1 | [`electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl`](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl) | AYZ0202 contact map consistent, nominal geometry. Representative family only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| B1 | Buzzer | BUZZER-CCV | No supported OOMP component family could be inferred. |
| C2 | 47uF | EIA3528 | Component family was inferred, but package size was not. |
| JP1 | LiPo | JST-2-SMD | No supported OOMP component family could be inferred. |
| JP2 | ARDUINO_SERIAL_PROGRAMSMD | 1X06-SMD | PCB pad count or mounting type conflicts with the inferred part. |
| S4 | Reset | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| U1 | ATMEGA328 | TQFP32-08 | No supported OOMP component family could be inferred. |
| U4 | MCP73831 | SOT23-5 | No supported OOMP component family could be inferred. |
| Y1 | 8MHz | RESONATOR-SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/ProtoSnap-LilyPad_Dev_Simple)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5217e7) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_proto_snap_lily_pad_dev_simple_lily_pad_dev_simple_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu](../../navigation/board_pattern/mcu/README.md) / [avr](../../navigation/board_pattern/mcu/avr/README.md) / [example_0023](../board_pattern_mcu_avr/example/example_0023/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Lily Pad Dev Simple modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [UART](../interface_digital_uart/example/example_0177/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0256/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0291/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0300/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0114/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0111/README.md) |

[Charger](#circuit-1) | [Reset](#circuit-2) | [Sew tabs](#circuit-3) | [Activity](#circuit-4) | [Microcontroller](#circuit-5) | [Buzzer](#circuit-6) | [Resonator](#circuit-7) | [Power · JST](#circuit-8) | [UART header](#circuit-9) | [VCC rail bypass](#circuit-10) | [Switch](#circuit-11) | [Test contacts](#circuit-12)

<a name="circuit-1"></a>
### Charger · U4 · MCP73831

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Charger · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5217e7&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [mcp73831](../../navigation/functional_block/battery/charger/mcp73831/README.md) / [example_0047](../functional_block_battery_charger_mcp73831/example/example_0047/README.md)<br>↳ Local bypass · C10 4.7uF · VBATT to GND | U4 MCP73831 (unmatched) · [C9 4.7uF](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) · [C10 4.7uF](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) · [R13 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |

<a name="circuit-2"></a>
### Reset · S4 · Reset

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Reset · S4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5217e7&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0144](../functional_block_programming_reset/example/example_0144/README.md) | S4 Reset (unmatched) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [R2 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |

<a name="circuit-3"></a>
### Sew tabs · LED+0 · SEWTAP6

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Sew tabs · LED+0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5217e7&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [sew_tab](../../navigation/functional_block/connector/sew_tab/README.md) / [example_0037](../functional_block_connector_sew_tab/example/example_0037/README.md) | LED+0 SEWTAP6 (unmatched) · LED+1 SEWTAP6 (unmatched) · LED+2 SEWTAP6 (unmatched) · LED+3 SEWTAP6 (unmatched) · LED-0 SEWTAP6 (unmatched) · LED-1 SEWTAP6 (unmatched) · LED-2 SEWTAP6 (unmatched) · LED-3 SEWTAP6 (unmatched) · U$32-0 SEWTAP6 (unmatched) · U$33+0 SEWTAP6 (unmatched) · A2/16 SEWTAP9 (unmatched) · A3/17 SEWTAP9 (unmatched) · A4/18 SEWTAP9 (unmatched) · A5/19 SEWTAP9 (unmatched) · U$1 SEWTAP9 (unmatched) · U$37 SEWTAP9 (unmatched) · U$39 SEWTAP9 (unmatched) · U$4 SEWTAP9 (unmatched) · U$41 SEWTAP9 (unmatched) · U$43 SEWTAP9 (unmatched) · U$45 SEWTAP9 (unmatched) |

<a name="circuit-4"></a>
### Activity · 4 × White · Status + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Activity · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5217e7&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0362](../functional_block_indicator_activity/example/example_0362/README.md) | [D1 Status](https://oom.lt/electronic_led_0603) · [R1 330](https://oom.lt/electronic_resistor_0402_330_ohm) |
| [B5 · Activity · LED0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5217e7&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0542](../functional_block_indicator_activity/example/example_0542/README.md) | [LED0 White](https://oom.lt/electronic_led_1206_white) · [R7 100](https://oom.lt/electronic_resistor_0603_100_ohm) |
| [B6 · Activity · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5217e7&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0543](../functional_block_indicator_activity/example/example_0543/README.md) | [LED1 White](https://oom.lt/electronic_led_1206_white) · [R8 100](https://oom.lt/electronic_resistor_0603_100_ohm) |
| [B7 · Activity · LED2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5217e7&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0544](../functional_block_indicator_activity/example/example_0544/README.md) | [LED2 White](https://oom.lt/electronic_led_1206_white) · [R9 100](https://oom.lt/electronic_resistor_0603_100_ohm) |
| [B8 · Activity · LED3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5217e7&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0545](../functional_block_indicator_activity/example/example_0545/README.md) | [LED3 White](https://oom.lt/electronic_led_1206_white) · [R10 100](https://oom.lt/electronic_resistor_0603_100_ohm) |
| [B9 · Activity · D4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5217e7&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0363](../functional_block_indicator_activity/example/example_0363/README.md) | [D4 Yellow](https://oom.lt/electronic_led_0603_yellow) · [R12 330](https://oom.lt/electronic_resistor_0402_330_ohm) |

<a name="circuit-5"></a>
### Microcontroller · U1 · ATMEGA328

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Microcontroller · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5217e7&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega328](../../navigation/functional_block/controller/microcontroller/atmega328/README.md) / [example_0019](../functional_block_controller_microcontroller_atmega328/example/example_0019/README.md)<br>↳ Local bypass · C3 1.0uF · VCC to GND | U1 ATMEGA328 (unmatched) · [C3 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |

<a name="circuit-6"></a>
### Buzzer · B1 · Buzzer

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Buzzer · B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5217e7&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [buzzer](../../navigation/functional_block/audio/buzzer/README.md) / [example_0012](../functional_block_audio_buzzer/example/example_0012/README.md) | B1 Buzzer (unmatched) |

<a name="circuit-7"></a>
### Resonator · Y1 · 8MHz

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Resonator · Y1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5217e7&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [resonator](../../navigation/functional_block/clock/resonator/README.md) / [example_0019](../functional_block_clock_resonator/example/example_0019/README.md) | Y1 8MHz (unmatched) |

<a name="circuit-8"></a>
### Power · JST · JP1 · 2 pads · 2 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Power · JST · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5217e7&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [example_0044](../functional_block_connector_battery/example/example_0044/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [jst](../../navigation/functional_block/connector/power/jst/README.md) / [2_mm](../../navigation/functional_block/connector/power/jst/2_mm/README.md) | JP1 LiPo (unmatched) |

<a name="circuit-9"></a>
### UART header · JP2 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B14 · UART header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5217e7&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1841](../functional_block_connector_header/example/example_1841/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | JP2 ARDUINO_SERIAL_PROGRAMSMD (unmatched) |

<a name="circuit-10"></a>
### VCC rail bypass · 0.1uF · 47uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B15 · VCC rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5217e7&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1388](../functional_block_power_supply_bypass/example/example_1388/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B16 · VCC rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5217e7&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0936](../functional_block_power_supply_bypass/example/example_0936/README.md) | C2 47uF (unmatched) |

<a name="circuit-11"></a>
### Switch · S1 · On/Off

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Switch · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5217e7&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switch](../../navigation/functional_block/power_supply/switch/README.md) / [example_0001](../functional_block_power_supply_switch/example/example_0001/README.md) | [S1 On/Off](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl) |

<a name="circuit-12"></a>
### Test contacts · 9 × TEST-POINT3X5

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Test contacts · PP-GND0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5217e7&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0497](../functional_block_test_contact/example/example_0497/README.md) | PP-GND0 TEST-POINT3X5 (unmatched) |
| [B19 · Test contacts · PP-MISO0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5217e7&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0498](../functional_block_test_contact/example/example_0498/README.md) | PP-MISO0 TEST-POINT3X5 (unmatched) |
| [B20 · Test contacts · PP-RST0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5217e7&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0500](../functional_block_test_contact/example/example_0500/README.md) | PP-RST0 TEST-POINT3X5 (unmatched) |
| [B21 · Test contacts · PP-SCK0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5217e7&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0501](../functional_block_test_contact/example/example_0501/README.md) | PP-SCK0 TEST-POINT3X5 (unmatched) |
| [B22 · Test contacts · TP-DTR0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5217e7&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0502](../functional_block_test_contact/example/example_0502/README.md) | TP-DTR0 TEST-POINT3X5 (unmatched) |
| [B23 · Test contacts · TP-RX0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5217e7&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0504](../functional_block_test_contact/example/example_0504/README.md) | TP-RX0 TEST-POINT3X5 (unmatched) |
| [B24 · Test contacts · TP-TX0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5217e7&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0505](../functional_block_test_contact/example/example_0505/README.md) | TP-TX0 TEST-POINT3X5 (unmatched) |
| [B25 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5217e7&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0503](../functional_block_test_contact/example/example_0503/README.md) | TP1 TEST-POINT3X5 (unmatched) |
| [B26 · Test contacts · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5217e7&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0607](../functional_block_test_contact/example/example_0607/README.md) | TP2 TEST-POINT3X5 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U1 ATMEGA328 value overrides ATMEGA168 symbol. The 8 MHz resonator gives no speed grade. S1 selects FTDI_VCC or VBATT. Separate test lands and sew tabs remain on sheet 1.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

26 blocks · 128 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B14) | FTDI serial | RXI/TXO meet U1. DTR reaches RST via C4. FTDI_VCC also powers U4. |
<!-- catalogue-blocks:end -->
