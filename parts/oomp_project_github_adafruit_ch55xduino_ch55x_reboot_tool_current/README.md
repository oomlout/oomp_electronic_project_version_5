# pcb/ch55xRebootTool/ch55xRebootTool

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

OOMP matched **20 of 29 eligible references (69.0%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 33 other references. The PCB contains 32 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3 | 3 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| F1, F2, F3 | 3 | [`electronic_fuse_1206_resettable`](https://oom.lt/electronic_fuse_1206_resettable) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1, J2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1, LED2 | 2 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R4 | 4 | [`electronic_resistor_0805_20000_ohm`](https://oom.lt/electronic_resistor_0805_20000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U2 | 1 | [`electronic_ic_microcontroller_enhanced_8051_sop_16_wch_ch552g`](https://oom.lt/electronic_ic_microcontroller_enhanced_8051_sop_16_wch_ch552g) | Catalogue order code or supplier number, footprint and pad count agree. | awaiting render |
| USB1, USB2, USB4 | 3 | [`electronic_connector_micro_usb_surface_mount_9_pin_rocketscream_micro_usb`](https://oom.lt/electronic_connector_micro_usb_surface_mount_9_pin_rocketscream_micro_usb) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC1 | CH443K | DCK_R-PDSO-G6 | No supported OOMP component family could be inferred. |
| IC2 | CH443K | DCK_R-PDSO-G6 | No supported OOMP component family could be inferred. |
| IC3 | 741G08DCKAHCT | SC70-5 | No supported OOMP component family could be inferred. |
| S1 | MOMENTARY-SWITCH-SPST-SMD-6.2MM-TALL | TACTILE_SWITCH_SMD_6.2MM_TALL | No supported OOMP component family could be inferred. |
| T1 | PMOSSOT23 | SOT-23 | No supported OOMP component family could be inferred. |
| T2 | PMOSSOT23 | SOT-23 | No supported OOMP component family could be inferred. |
| T3 | PMOSSOT23 | SOT-23 | No supported OOMP component family could be inferred. |
| USB3 | 292303-1 | 292303-1 | No supported OOMP component family could be inferred. |
| USB5 | 292303-1 | 292303-1 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/ch55xduino)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_ch55xduino_ch55x_reboot_tool_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [programming](../../navigation/board_pattern/programming/README.md) / [example_0001](../board_pattern_programming/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="ch55x Reboot Tool modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [USB data](../interface_digital_usb/example/example_0092/README.md) |
| [Component role](../component_role/README.md) | [USB receptacle](../component_role_connector_usb_receptacle/example/example_0075/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0192/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0223/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0224/README.md) |

[Boot](#circuit-1) | [Activity](#circuit-2) | [Indicator](#circuit-3) | [Microcontroller](#circuit-4) | [Capacitor](#circuit-5) | [Resistor](#circuit-6) | [Switch](#circuit-7) | [Transistor](#circuit-8) | [GPIO header](#circuit-9) | [USB](#circuit-10) | [And gate](#circuit-11) | [+5V rail bypass](#circuit-12) | [Load switch](#circuit-13) | [Overcurrent](#circuit-14) | [Test contacts](#circuit-15)

<a name="circuit-1"></a>
### Boot · S1 · MOMENTARY-SWITCH-SPST-SMD-6.2MM-TALL

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Boot · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [boot](../../navigation/functional_block/programming/boot/README.md) / [example_0005](../functional_block_programming_boot/example/example_0005/README.md) | S1 MOMENTARY-SWITCH-SPST-SMD-6.2MM-TALL (unmatched) · [R1 20K](https://oom.lt/electronic_resistor_0805_20000_ohm) |

<a name="circuit-2"></a>
### Activity · LED2 · P3.3

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Activity · LED2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0034](../functional_block_indicator_activity/example/example_0034/README.md) | [LED2 P3.3](https://oom.lt/electronic_led_0805) · [R3 20K](https://oom.lt/electronic_resistor_0805_20000_ohm) |

<a name="circuit-3"></a>
### Indicator · LED1 · PWR

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0029](../functional_block_indicator_status_power/example/example_0029/README.md) | [LED1 PWR](https://oom.lt/electronic_led_0805) · [R2 20K](https://oom.lt/electronic_resistor_0805_20000_ohm) |

<a name="circuit-4"></a>
### Microcontroller · U2 · CH552G

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Microcontroller · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [ch552](../../navigation/functional_block/controller/microcontroller/ch552/README.md) / [example_0001](../functional_block_controller_microcontroller_ch552/example/example_0001/README.md)<br>↳ Local bypass · C1 0.1uF · VCC to GND | [U2 CH552G](https://oom.lt/electronic_ic_microcontroller_enhanced_8051_sop_16_wch_ch552g) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |

<a name="circuit-5"></a>
### Capacitor · C4 · DNP

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Capacitor · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0127](../functional_block_analog_capacitor/example/example_0127/README.md) | C4 DNP (unmatched) |

<a name="circuit-6"></a>
### Resistor · 10K · 20K

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Resistor · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0123](../functional_block_analog_resistor/example/example_0123/README.md) | [R5 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B7 · Resistor · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0124](../functional_block_analog_resistor/example/example_0124/README.md) | [R4 20K](https://oom.lt/electronic_resistor_0805_20000_ohm) |

<a name="circuit-7"></a>
### Switch · 2 × CH443K

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Switch · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [switch](../../navigation/functional_block/analog/switch/README.md) / [example_0001](../functional_block_analog_switch/example/example_0001/README.md) | IC1 CH443K (unmatched) |
| [B9 · Switch · IC2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [switch](../../navigation/functional_block/analog/switch/README.md) / [example_0002](../functional_block_analog_switch/example/example_0002/README.md) | IC2 CH443K (unmatched) |

<a name="circuit-8"></a>
### Transistor · T3 · PMOSSOT23

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Transistor · T3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [example_0017](../functional_block_analog_transistor/example/example_0017/README.md) | T3 PMOSSOT23 (unmatched) |

<a name="circuit-9"></a>
### GPIO header · 2 × 7 pads · 2.54 mm · 3 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B11 · GPIO header · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0967](../functional_block_connector_header/example/example_0967/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [J1 CONN_07NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |
| [B12 · GPIO header · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0354](../functional_block_connector_header/example/example_0354/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [J2 CONN_07NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |
| [B13 · GPIO header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0355](../functional_block_connector_header/example/example_0355/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP1 PINHD-1X3](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |

<a name="circuit-10"></a>
### USB · 3 × ZX62-B-5PA · 2 × 292303-1

| Circuit and taxonomy | Components |
|---|---|
| [B14 · USB · USB3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0040](../functional_block_connector_usb/example/example_0040/README.md) | USB3 292303-1 (unmatched) |
| [B15 · USB · USB5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0041](../functional_block_connector_usb/example/example_0041/README.md) | USB5 292303-1 (unmatched) |
| [B16 · USB · USB1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0042](../functional_block_connector_usb/example/example_0042/README.md) | [USB1 ZX62-B-5PA](https://oom.lt/electronic_connector_micro_usb_surface_mount_9_pin_rocketscream_micro_usb) |
| [B17 · USB · USB2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0043](../functional_block_connector_usb/example/example_0043/README.md) | [USB2 ZX62-B-5PA](https://oom.lt/electronic_connector_micro_usb_surface_mount_9_pin_rocketscream_micro_usb) |
| [B18 · USB · USB4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0044](../functional_block_connector_usb/example/example_0044/README.md) | [USB4 ZX62-B-5PA](https://oom.lt/electronic_connector_micro_usb_surface_mount_9_pin_rocketscream_micro_usb) |

<a name="circuit-11"></a>
### And gate · IC3 · 74AHCT1G08DCK

| Circuit and taxonomy | Components |
|---|---|
| [B19 · And gate · IC3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [and_gate](../../navigation/functional_block/logic/and_gate/README.md) / [example_0001](../functional_block_logic_and_gate/example/example_0001/README.md) | IC3 74AHCT1G08DCK (unmatched) |

<a name="circuit-12"></a>
### +5V rail bypass · C3 · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B20 · +5V rail bypass · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0395](../functional_block_power_supply_bypass/example/example_0395/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |

<a name="circuit-13"></a>
### Load switch · 2 × PMOSSOT23

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Load switch · T1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [load_switch](../../navigation/functional_block/power_supply/load_switch/README.md) / [example_0004](../functional_block_power_supply_load_switch/example/example_0004/README.md) | T1 PMOSSOT23 (unmatched) |
| [B22 · Load switch · T2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [load_switch](../../navigation/functional_block/power_supply/load_switch/README.md) / [example_0005](../functional_block_power_supply_load_switch/example/example_0005/README.md) | T2 PMOSSOT23 (unmatched) |

<a name="circuit-14"></a>
### Overcurrent · 3 × PTCFUSE-1206

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Overcurrent · F1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [example_0002](../functional_block_protection_overcurrent/example/example_0002/README.md) | [F1 PTCFUSE-1206](https://oom.lt/electronic_fuse_1206_resettable) |
| [B24 · Overcurrent · F2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [example_0003](../functional_block_protection_overcurrent/example/example_0003/README.md) | [F2 PTCFUSE-1206](https://oom.lt/electronic_fuse_1206_resettable) |
| [B25 · Overcurrent · F3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [example_0004](../functional_block_protection_overcurrent/example/example_0004/README.md) | [F3 PTCFUSE-1206](https://oom.lt/electronic_fuse_1206_resettable) |

<a name="circuit-15"></a>
### Test contacts · 2 × TEST-POINT3X4

| Circuit and taxonomy | Components |
|---|---|
| [B26 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0107](../functional_block_test_contact/example/example_0107/README.md) | TP1 TEST-POINT3X4 (unmatched) |
| [B27 · Test contacts · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0108](../functional_block_test_contact/example/example_0108/README.md) | TP2 TEST-POINT3X4 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

IC1/2 read CH443K against 741G3157 symbols. P3.3 selects the USB pair. T1 and T2 control separate target and peripheral rails. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

27 blocks · 136 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B11) | Port 1 and reset | P1.1, P1.4–7 and RST reach U2. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B12) | Digital I/O | P3.0–4 reach U2. P3.3 also drives LED2. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B13) | Digital I/O | P3.0 and P3.1 reach U2 alongside ground. |
<!-- catalogue-blocks:end -->
