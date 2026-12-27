# Hardware/LilyPad_USB_Plus_Standalone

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

OOMP matched **32 of 42 eligible references (76.2%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 90 other references. The PCB contains 101 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2, C3, C4 | 3 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5 | 1 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6, C7, C8 | 3 | [`electronic_capacitor_0603_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED2 | 1 | [`electronic_led_0603_yellow`](https://oom.lt/electronic_led_0603_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED3 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED4, LED5, LED6, LED7, LED8, LED9 | 6 | [`electronic_led_0603_white`](https://oom.lt/electronic_led_0603_white) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R7, R14 | 3 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5, R15, R16 | 4 | [`electronic_resistor_0402_22_ohm`](https://oom.lt/electronic_resistor_0402_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8, R9, R10, R11, R12, R13 | 6 | [`electronic_resistor_0402_470_ohm`](https://oom.lt/electronic_resistor_0402_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | 3A/40V/500mV | SMA-DIODE | Component family was inferred, but package size was not. |
| D10 | XZM2CRKM2DGFBB45SCCB | PLCC4SMDLED | Component family was inferred, but package size was not. |
| J15 | AMP FCI 10103594-0001LF | USB-MICROB-PTH | No supported OOMP component family could be inferred. |
| J16 | JST_2MM_MALE | JST-2-SMD | No supported OOMP component family could be inferred. |
| S1 | SWITCH-DPDT-SMD-AYZ0202 | SWITCH_DPDT_SMD_AYZ0202 | No supported OOMP component family could be inferred. |
| S2 | !RESET | TACTILE_SWITCH_SMD_5.2MM | No supported OOMP component family could be inferred. |
| U1 | MCP73831 | SOT23-5 | No supported OOMP component family could be inferred. |
| U2 | 3.3V | SOT23-5 | No supported OOMP component family could be inferred. |
| U5 | 32U4 | QFN-44-PAD_1_1-LESS_PASTE | No supported OOMP component family could be inferred. |
| Y1 | 8MHz | RESONATOR-SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/LilyPad_USB_Plus_Standalone)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_lily_pad_usb_plus_standalone_lily_pad_usb_plus_standalone_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [usb](../../navigation/board_pattern/mcu_breakout/usb/README.md) / [sparkfun](../../navigation/board_pattern/mcu_breakout/usb/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Lily Pad USB Plus Standalone modules">](oomp_normalized/presentation/module_square.svg)

[Battery](#battery-blocks) | [Connector](#connector-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Clock](#clock-blocks) | [Input](#input-blocks) | [Programming](#programming-blocks) | [Test](#test-blocks)

### Battery blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Cell charger](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [mcp73831](../../navigation/functional_block/battery/charger/mcp73831/README.md) / [sparkfun](../../navigation/functional_block/battery/charger/mcp73831/sparkfun/README.md) / [spar_a8c1f3](../../navigation/functional_block/battery/charger/mcp73831/sparkfun/spar_a8c1f3/README.md) | U1 MCP73831 (unmatched) · [R2 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R1 330](https://oom.lt/electronic_resistor_0603_330_ohm) · [LED1 RED](https://oom.lt/electronic_led_0603_red) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Sew tabs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [sew_tab](../../navigation/functional_block/connector/sew_tab/README.md) / [sparkfun](../../navigation/functional_block/connector/sew_tab/sparkfun/README.md) / [spar_a8c1f3](../../navigation/functional_block/connector/sew_tab/sparkfun/spar_a8c1f3/README.md) | J1 SEWTAP_LONG-2SIDE (unmatched) · J10 SEWTAP_LONG-2SIDE (unmatched) · J11 SEWTAP_LONG-2SIDE (unmatched) · J12 SEWTAP_LONG-2SIDE (unmatched) · J13 SEWTAP_LONG-2SIDE (unmatched) · J14 SEWTAP_LONG-2SIDE (unmatched) · J2 SEWTAP_LONG-2SIDE (unmatched) · J3 SEWTAP_LONG-2SIDE (unmatched) · J4 SEWTAP_LONG-2SIDE (unmatched) · J5 SEWTAP_LONG-2SIDE (unmatched) · J6 SEWTAP_LONG-2SIDE (unmatched) · J7 SEWTAP_LONG-2SIDE (unmatched) · J8 SEWTAP_LONG-2SIDE (unmatched) · J9 SEWTAP_LONG-2SIDE (unmatched) |
| [B21 · Jst](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [sparkfun](../../navigation/functional_block/connector/jst/sparkfun/README.md) / [spar_a8c1f3](../../navigation/functional_block/connector/jst/sparkfun/spar_a8c1f3/README.md) | J16 JST_2MM_MALE (unmatched) |
| [B22 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [sparkfun](../../navigation/functional_block/connector/usb/sparkfun/README.md) / [spar_a8c1f3](../../navigation/functional_block/connector/usb/sparkfun/spar_a8c1f3/README.md) | J15 AMP FCI 10103594-0001LF (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_a8c1f3](../../navigation/functional_block/indicator/activity/sparkfun/spar_a8c1f3/README.md) | [LED3 GREEN](https://oom.lt/electronic_led_0603_green) · [R7 330](https://oom.lt/electronic_resistor_0603_330_ohm) |
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_a8c1f3_b4](../../navigation/functional_block/indicator/activity/sparkfun/spar_a8c1f3_b4/README.md) | [LED4 WHITE](https://oom.lt/electronic_led_0603_white) · [R8 470](https://oom.lt/electronic_resistor_0402_470_ohm) |
| [B5 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_a8c1f3_b5](../../navigation/functional_block/indicator/activity/sparkfun/spar_a8c1f3_b5/README.md) | [LED5 WHITE](https://oom.lt/electronic_led_0603_white) · [R9 470](https://oom.lt/electronic_resistor_0402_470_ohm) |
| [B6 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_a8c1f3_b6](../../navigation/functional_block/indicator/activity/sparkfun/spar_a8c1f3_b6/README.md) | [LED6 WHITE](https://oom.lt/electronic_led_0603_white) · [R10 470](https://oom.lt/electronic_resistor_0402_470_ohm) |
| [B7 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_a8c1f3_b7](../../navigation/functional_block/indicator/activity/sparkfun/spar_a8c1f3_b7/README.md) | [LED7 WHITE](https://oom.lt/electronic_led_0603_white) · [R11 470](https://oom.lt/electronic_resistor_0402_470_ohm) |
| [B8 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_a8c1f3_b8](../../navigation/functional_block/indicator/activity/sparkfun/spar_a8c1f3_b8/README.md) | [LED8 WHITE](https://oom.lt/electronic_led_0603_white) · [R12 470](https://oom.lt/electronic_resistor_0402_470_ohm) |
| [B9 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_a8c1f3_b9](../../navigation/functional_block/indicator/activity/sparkfun/spar_a8c1f3_b9/README.md) | [LED9 WHITE](https://oom.lt/electronic_led_0603_white) · [R13 470](https://oom.lt/electronic_resistor_0402_470_ohm) |
| [B10 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_a8c1f3_b10](../../navigation/functional_block/indicator/activity/sparkfun/spar_a8c1f3_b10/README.md) | [LED2 Yellow](https://oom.lt/electronic_led_0603_yellow) · [R6 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) |
| [B23 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/sparkfun/README.md) / [spar_a8c1f3](../../navigation/functional_block/indicator/status/sparkfun/spar_a8c1f3/README.md) | D10 XZM2CRKM2DGFBB45SCCB (unmatched) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · 32U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega32u4](../../navigation/functional_block/controller/microcontroller/atmega32u4/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/atmega32u4/sparkfun/README.md) / [spar_a8c1f3](../../navigation/functional_block/controller/microcontroller/atmega32u4/sparkfun/spar_a8c1f3/README.md) | U5 32U4 (unmatched) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C5 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · 3.3V](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/sparkfun/README.md) / [spar_a8c1f3](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/sparkfun/spar_a8c1f3/README.md) | U2 3.3V (unmatched) · [C6 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |
| [B25 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_a8c1f3](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_a8c1f3/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B26 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_a8c1f3_b26](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_a8c1f3_b26/README.md) | [C7 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_a8c1f3](../../navigation/functional_block/analog/capacitor/sparkfun/spar_a8c1f3/README.md) | [C8 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |
| [B14 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [sparkfun](../../navigation/functional_block/analog/diode/sparkfun/README.md) / [spar_a8c1f3](../../navigation/functional_block/analog/diode/sparkfun/spar_a8c1f3/README.md) | D1 3A/40V/500mV (unmatched) |
| [B15 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_a8c1f3](../../navigation/functional_block/analog/resistor/sparkfun/spar_a8c1f3/README.md) | [R15 22](https://oom.lt/electronic_resistor_0402_22_ohm) |
| [B16 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_a8c1f3_b16](../../navigation/functional_block/analog/resistor/sparkfun/spar_a8c1f3_b16/README.md) | [R16 22](https://oom.lt/electronic_resistor_0402_22_ohm) |
| [B17 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_a8c1f3_b17](../../navigation/functional_block/analog/resistor/sparkfun/spar_a8c1f3_b17/README.md) | [R4 22](https://oom.lt/electronic_resistor_0402_22_ohm) |
| [B18 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_a8c1f3_b18](../../navigation/functional_block/analog/resistor/sparkfun/spar_a8c1f3_b18/README.md) | [R5 22](https://oom.lt/electronic_resistor_0402_22_ohm) |
| [B19 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_a8c1f3_b19](../../navigation/functional_block/analog/resistor/sparkfun/spar_a8c1f3_b19/README.md) | [R14 330](https://oom.lt/electronic_resistor_0603_330_ohm) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Crystal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [sparkfun](../../navigation/functional_block/clock/crystal/sparkfun/README.md) / [spar_a8c1f3](../../navigation/functional_block/clock/crystal/sparkfun/spar_a8c1f3/README.md) | Y1 8MHz (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_a8c1f3](../../navigation/functional_block/input/switch/sparkfun/spar_a8c1f3/README.md) | S1 SWITCH-DPDT-SMD-AYZ0202 (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B27 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [sparkfun](../../navigation/functional_block/programming/reset/sparkfun/README.md) / [spar_a8c1f3](../../navigation/functional_block/programming/reset/sparkfun/spar_a8c1f3/README.md) | S2 !RESET (unmatched) |
| [B28 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [sparkfun](../../navigation/functional_block/programming/reset_bias/sparkfun/README.md) / [spar_53c1be](../../navigation/functional_block/programming/reset_bias/sparkfun/spar_53c1be/README.md) | [R3 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B29 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_51fca1](../../navigation/functional_block/test/contact/sparkfun/spar_51fca1/README.md) | TP1 TEST-POINT3 (unmatched) |
| [B30 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_51fca1_b12](../../navigation/functional_block/test/contact/sparkfun/spar_51fca1_b12/README.md) | TP2 TEST-POINT3 (unmatched) |
| [B31 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_51fca1_b13](../../navigation/functional_block/test/contact/sparkfun/spar_51fca1_b13/README.md) | TP3 TEST-POINT3 (unmatched) |
| [B32 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_a8c1f3](../../navigation/functional_block/test/contact/sparkfun/spar_a8c1f3/README.md) | TP4 TEST-POINT3 (unmatched) |
| [B33 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_45b3d3_b30](../../navigation/functional_block/test/contact/sparkfun/spar_45b3d3_b30/README.md) | TP5 TEST-POINT3 (unmatched) |
| [B34 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_dc4543](../../navigation/functional_block/test/contact/sparkfun/spar_dc4543/README.md) | TP6 TEST-POINT3 (unmatched) |
| [B35 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_a8c1f3_b35](../../navigation/functional_block/test/contact/sparkfun/spar_a8c1f3_b35/README.md) | TP7 TEST-POINT3 (unmatched) |
| [B36 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_a8c1f3_b36](../../navigation/functional_block/test/contact/sparkfun/spar_a8c1f3_b36/README.md) | TP8 TEST-POINT3 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

USB data crosses R4 and R5. S1 controls regulator enable. D1 links the battery and VCC_1. J1 to J14 are sew contacts. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

36 blocks · 180 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.
<!-- catalogue-blocks:end -->
