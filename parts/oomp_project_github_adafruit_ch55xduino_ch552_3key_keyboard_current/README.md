# pcb/keyboard/ch552_3key_keyboard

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

OOMP matched **7 of 10 eligible references (70.0%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 11 other references. The PCB contains 11 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED2 | 1 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R3 | 2 | [`electronic_resistor_0805_20000_ohm`](https://oom.lt/electronic_resistor_0805_20000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U2 | 1 | [`electronic_ic_microcontroller_enhanced_8051_sop_16_wch_ch552g`](https://oom.lt/electronic_ic_microcontroller_enhanced_8051_sop_16_wch_ch552g) | Catalogue order code or supplier number, footprint and pad count agree. | awaiting render |
| USB1 | 1 | [`electronic_connector_micro_usb_surface_mount_9_pin_rocketscream_micro_usb`](https://oom.lt/electronic_connector_micro_usb_surface_mount_9_pin_rocketscream_micro_usb) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| KEY1 | KEYSWITCH-SMDLED-MXHSPCB-1U-SMDLED | MXHSPCB-1U-SMDLED | Component family was inferred, but package size was not. |
| KEY2 | KEYSWITCH-SMDLED-MXHSPCB-1U-SMDLED | MXHSPCB-1U-SMDLED | Component family was inferred, but package size was not. |
| KEY3 | KEYSWITCH-SMDLED-MXHSPCB-1U-SMDLED | MXHSPCB-1U-SMDLED | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/ch55xduino)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1846ab) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_ch55xduino_ch552_3key_keyboard_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [input](../../navigation/board_pattern/input/README.md) / [keyboard](../../navigation/board_pattern/input/keyboard/README.md) / [example_0001](../board_pattern_input_keyboard/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="ch552 3key keyboard modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [USB data](../interface_digital_usb/example/example_0044/README.md) |
| [Component role](../component_role/README.md) | [USB receptacle](../component_role_connector_usb_receptacle/example/example_0036/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0081/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0095/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0095/README.md) |

[Activity](#circuit-1) | [Microcontroller](#circuit-2) | [Resistor](#circuit-3) | [Strap](#circuit-4) | [USB](#circuit-5) | [Illuminated switch](#circuit-6) | [3.3V rail bypass](#circuit-7)

<a name="circuit-1"></a>
### Activity · LED2 · P3.3

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Activity · LED2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1846ab&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0034](../functional_block_indicator_activity/example/example_0034/README.md) | [LED2 P3.3](https://oom.lt/electronic_led_0805) · [R3 20K](https://oom.lt/electronic_resistor_0805_20000_ohm) |

<a name="circuit-2"></a>
### Microcontroller · U2 · CH552G

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Microcontroller · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1846ab&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [ch552g](../../navigation/functional_block/controller/microcontroller/ch552g/README.md) / [example_0001](../functional_block_controller_microcontroller_ch552g/example/example_0001/README.md)<br>↳ Local bypass · C1 0.1uF · +5V to GND | [U2 CH552G](https://oom.lt/electronic_ic_microcontroller_enhanced_8051_sop_16_wch_ch552g) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |

<a name="circuit-3"></a>
### Resistor · R1 · 20K

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Resistor · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1846ab&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0088](../functional_block_analog_resistor/example/example_0088/README.md) | [R1 20K](https://oom.lt/electronic_resistor_0805_20000_ohm) |

<a name="circuit-4"></a>
### Strap · SJ1 · SJ

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Strap · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1846ab&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0040](../functional_block_configuration_strap/example/example_0040/README.md) | SJ1 SJ (unmatched) |

<a name="circuit-5"></a>
### USB · USB1 · ZX62-B-5PA

| Circuit and taxonomy | Components |
|---|---|
| [B5 · USB · USB1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1846ab&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0018](../functional_block_connector_usb/example/example_0018/README.md) | [USB1 ZX62-B-5PA](https://oom.lt/electronic_connector_micro_usb_surface_mount_9_pin_rocketscream_micro_usb) |

<a name="circuit-6"></a>
### Illuminated switch · 3 × KEYSWITCH-SMDLED-MXHSPCB-1U-SMDLED

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Illuminated switch · KEY1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1846ab&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [illuminated_switch](../../navigation/functional_block/input/illuminated_switch/README.md) / [example_0001](../functional_block_input_illuminated_switch/example/example_0001/README.md) | KEY1 KEYSWITCH-SMDLED-MXHSPCB-1U-SMDLED (unmatched) |
| [B7 · Illuminated switch · KEY2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1846ab&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [illuminated_switch](../../navigation/functional_block/input/illuminated_switch/README.md) / [example_0002](../functional_block_input_illuminated_switch/example/example_0002/README.md) | KEY2 KEYSWITCH-SMDLED-MXHSPCB-1U-SMDLED (unmatched) |
| [B8 · Illuminated switch · KEY3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1846ab&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [illuminated_switch](../../navigation/functional_block/input/illuminated_switch/README.md) / [example_0003](../functional_block_input_illuminated_switch/example/example_0003/README.md) | KEY3 KEYSWITCH-SMDLED-MXHSPCB-1U-SMDLED (unmatched) |

<a name="circuit-7"></a>
### 3.3V rail bypass · C2 · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B9 · 3.3V rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1846ab&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0111](../functional_block_power_supply_bypass/example/example_0111/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

9 blocks · 51 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.
<!-- catalogue-blocks:end -->
