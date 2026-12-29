# Adafruit AR1100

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

OOMP matched **15 of 18 eligible references (83.3%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 20 other references. The PCB contains 23 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| CN1, CN2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2, D3 | 2 | [`electronic_diode_switching_sod_323_onsemi_1n4148ws`](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| IC1 | 1 | [`electronic_ic_controller_resistive_touch_screen_ssop_20_microchip_ar1100_i_ss`](https://oom.lt/electronic_ic_controller_resistive_touch_screen_ssop_20_microchip_ar1100_i_ss) | AR1100 contact map consistent, probable geometry. Representative family only. | awaiting render |
| LED1 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0805_470_ohm`](https://oom.lt/electronic_resistor_0805_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0805_20000_ohm`](https://oom.lt/electronic_resistor_0805_20000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$2, U$4, U$5, U$6 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U$7 | FPC_4PIN_12969 | FPC_CONN_1MM_DUAL_4P | No supported OOMP component family could be inferred. |
| X1 | USBMINIB | USB-MINIB | No supported OOMP component family could be inferred. |
| Y1 | 12MHz | RESONATOR-SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-AR1100-Resistive-Touch-Controller-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7f0f0e) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_ar1100_resistive_touch_controller_pcb_adafruit_ar1100_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [input](../../navigation/board_pattern/input/README.md) / [touch](../../navigation/board_pattern/input/touch/README.md) / [example_0011](../board_pattern_input_touch/example/example_0011/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit AR1100 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [UART](../interface_digital_uart/example/example_0265/README.md) · [USB data](../interface_digital_usb/example/example_0182/README.md) |
| [Component role](../component_role/README.md) | [USB receptacle](../component_role_connector_usb_receptacle/example/example_0141/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0407/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0453/README.md) |

[Diode or](#circuit-1) | [Activity](#circuit-2) | [Capacitor](#circuit-3) | [Resistor](#circuit-4) | [Crystal](#circuit-5) | [Flex](#circuit-6) | [Data only header](#circuit-7) | [UART header](#circuit-8) | [USB](#circuit-9) | [Touch](#circuit-10) | [VDD rail bypass](#circuit-11)

<a name="circuit-1"></a>
### Diode or · D2 · 1N4148

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Diode or · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7f0f0e&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [diode_or](../../navigation/functional_block/power_supply/diode_or/README.md) / [example_0010](../functional_block_power_supply_diode_or/example/example_0010/README.md) | [D2 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) · [D3 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |

<a name="circuit-2"></a>
### Activity · LED1 · RED

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Activity · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7f0f0e&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0174](../functional_block_indicator_activity/example/example_0174/README.md) | [LED1 RED](https://oom.lt/electronic_led_0805_red) · [R1 470](https://oom.lt/electronic_resistor_0805_470_ohm) |

<a name="circuit-3"></a>
### Capacitor · C3 · 10uF

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Capacitor · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7f0f0e&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0252](../functional_block_analog_capacitor/example/example_0252/README.md) | [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-4"></a>
### Resistor · R2 · 20K

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Resistor · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7f0f0e&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0188](../functional_block_analog_resistor/example/example_0188/README.md) | [R2 20K](https://oom.lt/electronic_resistor_0805_20000_ohm) |

<a name="circuit-5"></a>
### Crystal · Y1 · 12MHz

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Crystal · Y1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7f0f0e&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0036](../functional_block_clock_crystal/example/example_0036/README.md) | Y1 12MHz (unmatched) |

<a name="circuit-6"></a>
### Flex · U$7 · FPC_4PIN_12969

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Flex · U$7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7f0f0e&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [flex](../../navigation/functional_block/connector/flex/README.md) / [example_0006](../functional_block_connector_flex/example/example_0006/README.md) | U$7 FPC_4PIN_12969 (unmatched) |

<a name="circuit-7"></a>
### Data only header · CN1 · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Data only header · CN1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7f0f0e&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0630](../functional_block_connector_header/example/example_0630/README.md)<br>CN1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [CN1 1X4-CLEANBIG](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-8"></a>
### UART header · CN2 · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B8 · UART header · CN2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7f0f0e&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0631](../functional_block_connector_header/example/example_0631/README.md)<br>CN2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [CN2 1X4-CLEANBIG](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-9"></a>
### USB · X1 · USBMINIB

| Circuit and taxonomy | Components |
|---|---|
| [B9 · USB · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7f0f0e&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0089](../functional_block_connector_usb/example/example_0089/README.md) | X1 USBMINIB (unmatched) |

<a name="circuit-10"></a>
### Touch · IC1 · AR1100_SSOP

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Touch · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7f0f0e&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [touch](../../navigation/functional_block/input/touch/README.md) / [ar1100](../../navigation/functional_block/input/touch/ar1100/README.md) / [example_0003](../functional_block_input_touch_ar1100/example/example_0003/README.md) | [IC1 AR1100_SSOP](https://oom.lt/electronic_ic_controller_resistive_touch_screen_ssop_20_microchip_ar1100_i_ss) |

<a name="circuit-11"></a>
### VDD rail bypass · 0.1uF · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B11 · VDD rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7f0f0e&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0488](../functional_block_power_supply_bypass/example/example_0488/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B12 · VDD rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7f0f0e&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0243](../functional_block_power_supply_bypass/example/example_0243/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Check AR1100_SSOP against TSSOP20-5.3MMBODY. R2 couples WAKE to X−. D2 and D3 feed VDD.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

12 blocks · 60 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [CN1](oomp_normalized/presentation/functional_blocks.html#B7) | Touch contacts | X+, X−, Y+ and Y− share IC1 and the flex socket. |
| [CN2](oomp_normalized/presentation/functional_blocks.html#B8) | Serial access | RX and TX reach IC1. +5V feeds D3. |
<!-- catalogue-blocks:end -->
