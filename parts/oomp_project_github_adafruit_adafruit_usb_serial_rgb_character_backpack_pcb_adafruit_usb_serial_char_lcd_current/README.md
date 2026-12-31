# Adafruit USB Serial Char LCD

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_usb_serial_rgb_character_backpack_pcb_adafruit_usb_serial_char_lcd_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_usb_serial_rgb_character_backpack_pcb_adafruit_usb_serial_char_lcd_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| KiCad populated view | Isometric view |
| :---: | :---: |
| [![KiCad populated view](oomp_normalized/presentation/previews/pcb_3d_populated.webp)](oomp_normalized/presentation/images/pcb_3d_populated.png) | [![Isometric view](oomp_normalized/presentation/previews/pcb_isometric.webp)](oomp_normalized/presentation/images/pcb_isometric.png) |

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **16 of 24 eligible references (66.7%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 29 other references. The PCB contains 28 footprints. The last render placed 15 component models. Check model coverage for LED0, CN1, T1, T2, ISP6, X3, CN3, IC2, T3.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C5 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C3 | 2 | [`electronic_capacitor_0805_18_pico_farad`](https://oom.lt/electronic_capacitor_0805_18_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C4 | 1 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| F1 | 1 | [`electronic_fuse_1206_resettable`](https://oom.lt/electronic_fuse_1206_resettable) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_18_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_18_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED0 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1, R2 | 2 | [`electronic_resistor_0805_22_ohm`](https://oom.lt/electronic_resistor_0805_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R5, R6, R7 | 4 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| USB0 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CN1 | miniB | USB-MINIB_LARGER | Component family was inferred, but package size was not. |
| CN3 | JST-PH-3 | JSTPH3 | Component family was inferred, but package size was not. |
| IC2 | AT90USB162 | TQFP32-08 | No supported OOMP component family could be inferred. |
| ISP6 | PINHD-2X3THM | ISP6 | No supported OOMP component family could be inferred. |
| T1 | MMBT222 | SOT23-BEC | No supported OOMP component family could be inferred. |
| T2 | MMBT222 | SOT23-BEC | No supported OOMP component family could be inferred. |
| T3 | MMBT222 | SOT23-BEC | No supported OOMP component family could be inferred. |
| X3 | 16MHz | NX5032 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **95 DRC violations** (4 errors and 91 warnings) and **18 unconnected items**. 10 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-USB-Serial-RGB-Character-Backpack-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ae0438) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_usb_serial_rgb_character_backpack_pcb_adafruit_usb_serial_char_lcd_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display](../../navigation/board_pattern/display/README.md) / [lcd](../../navigation/board_pattern/display/lcd/README.md) / [example_0008](../board_pattern_display_lcd/example/example_0008/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit USB Serial Char LCD modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [SPI](../interface_digital_spi/example/example_0305/README.md) · [UART](../interface_digital_uart/example/example_0368/README.md) · [USB data](../interface_digital_usb/example/example_0252/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0565/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0630/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0635/README.md) |

**Still to verify** · Verify IC2 AT90USB162 against the ATMEGA32U2 device mapping.

[Crystal network](#circuit-1) | [Usb filter](#circuit-2) | [Backlight](#circuit-3) | [Indicator](#circuit-4) | [Microcontroller](#circuit-5) | [Power and data header](#circuit-6) | [UART header](#circuit-7) | [Power and data · JST PH](#circuit-8) | [+5V rail bypass](#circuit-9) | [Debug port](#circuit-10) | [Fuse](#circuit-11)

<a name="circuit-1"></a>
### Crystal network · X3 · 16MHz

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Crystal network · X3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ae0438&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal_network](../../navigation/functional_block/clock/crystal_network/README.md) / [example_0007](../functional_block_clock_crystal_network/example/example_0007/README.md) | X3 16MHz (unmatched) · [C2 18pF](https://oom.lt/electronic_capacitor_0805_18_pico_farad) · [C3 18pF](https://oom.lt/electronic_capacitor_0805_18_pico_farad) |

<a name="circuit-2"></a>
### Usb filter · CN1 · miniB

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Usb filter · CN1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ae0438&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_filter](../../navigation/functional_block/communication/usb_filter/README.md) / [example_0011](../functional_block_communication_usb_filter/example/example_0011/README.md)<br>USB0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [header](../../navigation/functional_block/connector/usb/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/usb/header/2_54_mm/README.md) | CN1 miniB (unmatched) · [USB0 MALE](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) · [R1 22](https://oom.lt/electronic_resistor_0805_22_ohm) · [R2 22](https://oom.lt/electronic_resistor_0805_22_ohm) |

<a name="circuit-3"></a>
### Backlight · 3 × MMBT222

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Backlight · T1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ae0438&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [backlight](../../navigation/functional_block/drive/backlight/README.md) / [example_0026](../functional_block_drive_backlight/example/example_0026/README.md) | T1 MMBT222 (unmatched) · [R7 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |
| [B4 · Backlight · T2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ae0438&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [backlight](../../navigation/functional_block/drive/backlight/README.md) / [example_0027](../functional_block_drive_backlight/example/example_0027/README.md) | T2 MMBT222 (unmatched) · [R6 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |
| [B5 · Backlight · T3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ae0438&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [backlight](../../navigation/functional_block/drive/backlight/README.md) / [example_0028](../functional_block_drive_backlight/example/example_0028/README.md) | T3 MMBT222 (unmatched) · [R5 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |

<a name="circuit-4"></a>
### Indicator · LED0 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Indicator · LED0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ae0438&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0094](../functional_block_indicator_status_power/example/example_0094/README.md) | [LED0 RED](https://oom.lt/electronic_led_0805_red) · [R3 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |

<a name="circuit-5"></a>
### Microcontroller · IC2 · AT90USB162

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Microcontroller · IC2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ae0438&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [at90usb162](../../navigation/functional_block/controller/microcontroller/at90usb162/README.md) / [example_0001](../functional_block_controller_microcontroller_at90usb162/example/example_0001/README.md)<br>↳ Local bypass · C4 0.1uF · +5V to GND | IC2 AT90USB162 (unmatched) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-6"></a>
### Power and data header · JP1 · 18 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Power and data header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ae0438&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0882](../functional_block_connector_header/example/example_0882/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP1 CHARLCD](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_18_pin) |

<a name="circuit-7"></a>
### UART header · U$1 · 10 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B9 · UART header · U$1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ae0438&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0883](../functional_block_connector_header/example/example_0883/README.md)<br>U$1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [U$1 PINHD-1X10](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |

<a name="circuit-8"></a>
### Power and data · JST PH · CN3 · 3 pads · 2 mm

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Power and data · JST PH · CN3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ae0438&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [example_0005](../functional_block_connector_uart/example/example_0005/README.md)<br>CN3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [jst](../../navigation/functional_block/connector/power_and_data/jst/README.md) / [ph](../../navigation/functional_block/connector/power_and_data/jst/ph/README.md) / [2_mm](../../navigation/functional_block/connector/power_and_data/jst/ph/2_mm/README.md) | CN3 JST-PH-3 (unmatched) |

<a name="circuit-9"></a>
### +5V rail bypass · C5 · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B11 · +5V rail bypass · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ae0438&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0618](../functional_block_power_supply_bypass/example/example_0618/README.md) | [C5 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-10"></a>
### Debug port · ISP6 · PINHD-2X3THM

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Debug port · ISP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ae0438&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debug_port](../../navigation/functional_block/programming/debug_port/README.md) / [example_0011](../functional_block_programming_debug_port/example/example_0011/README.md) | ISP6 PINHD-2X3THM (unmatched) |

<a name="circuit-11"></a>
### Fuse · F1 · 500mA

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Fuse · F1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ae0438&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [fuse](../../navigation/functional_block/protection/fuse/README.md) / [example_0010](../functional_block_protection_fuse/example/example_0010/README.md) | [F1 500mA](https://oom.lt/electronic_fuse_1206_resettable) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1 DB0 to DB3 are singleton nets. CN3 exposes RX, ISP6 handles programming and U$1 adds TX, reset and GPIO. IC2 is marked AT90USB162 on an ATMEGA32U2 symbol. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

13 blocks · 116 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Verify IC2 AT90USB162 against the ATMEGA32U2 device mapping.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [USB0](oomp_normalized/presentation/functional_blocks.html#B2) | USB data | Access the USB data pair · Exposes D+, D-, GND, VBUS · connects to CN1 miniB / R2 22 |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B8) | Control and status | Use the control or status pins · Exposes +5V, BLUE, CONTRAST, DB4, DB5, DB6, DB7 and more · connects to IC2 AT90USB162 / T3 MMBT222 |
| [U$1](oomp_normalized/presentation/functional_blocks.html#B9) | UART serial | Connect serial transmit and receive lines · Exposes +3V3, +5V, GND, PB0, PC2, PC4, PC7 and more · connects to IC2 AT90USB162 / ISP6 PINHD-2X3THM |
<!-- catalogue-blocks:end -->
