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

OOMP matched **19 of 29 eligible references (65.5%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 33 other references. The PCB contains 32 footprints. Assembly placement coverage is unavailable.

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
| U2 | CH552G | MY_IC_SO16 | No supported OOMP component family could be inferred. |
| USB3 | 292303-1 | 292303-1 | No supported OOMP component family could be inferred. |
| USB5 | 292303-1 | 292303-1 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/ch55xduino)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_ch55xduino_ch55x_reboot_tool_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [programmer](../../navigation/board_pattern/programmer/README.md) / [usb](../../navigation/board_pattern/programmer/usb/README.md) / [adafruit](../../navigation/board_pattern/programmer/usb/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="ch55x Reboot Tool modules">](oomp_normalized/presentation/module_square.svg)

[Programming](#programming-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Analog](#analog-blocks) | [Connector](#connector-blocks) | [Logic](#logic-blocks) | [Power supply](#power-supply-blocks) | [Protection](#protection-blocks) | [Test](#test-blocks)

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · D+ selection](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [boot](../../navigation/functional_block/programming/boot/README.md) / [adafruit](../../navigation/functional_block/programming/boot/adafruit/README.md) / [adaf_3cfcf5](../../navigation/functional_block/programming/boot/adafruit/adaf_3cfcf5/README.md) | S1 MOMENTARY-SWITCH-SPST-SMD-6.2MM-TALL (unmatched) · [R1 20K](https://oom.lt/electronic_resistor_0805_20000_ohm) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_1846ab_b1](../../navigation/functional_block/indicator/activity/adafruit/adaf_1846ab_b1/README.md) | [LED2 P3.3](https://oom.lt/electronic_led_0805) · [R3 20K](https://oom.lt/electronic_resistor_0805_20000_ohm) |
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [adafruit](../../navigation/functional_block/indicator/status/power/adafruit/README.md) / [adaf_3cfcf5](../../navigation/functional_block/indicator/status/power/adafruit/adaf_3cfcf5/README.md) | [LED1 PWR](https://oom.lt/electronic_led_0805) · [R2 20K](https://oom.lt/electronic_resistor_0805_20000_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · CH552G](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [ch552](../../navigation/functional_block/controller/microcontroller/ch552/README.md) / [adafruit](../../navigation/functional_block/controller/microcontroller/ch552/adafruit/README.md) / [adaf_3cfcf5](../../navigation/functional_block/controller/microcontroller/ch552/adafruit/adaf_3cfcf5/README.md) | U2 CH552G (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_3cfcf5](../../navigation/functional_block/analog/capacitor/adafruit/adaf_3cfcf5/README.md) | C4 DNP (unmatched) |
| [B6 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_3cfcf5](../../navigation/functional_block/analog/resistor/adafruit/adaf_3cfcf5/README.md) | [R5 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B7 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_3cfcf5_b7](../../navigation/functional_block/analog/resistor/adafruit/adaf_3cfcf5_b7/README.md) | [R4 20K](https://oom.lt/electronic_resistor_0805_20000_ohm) |
| [B8 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [switch](../../navigation/functional_block/analog/switch/README.md) / [adafruit](../../navigation/functional_block/analog/switch/adafruit/README.md) / [adaf_3cfcf5](../../navigation/functional_block/analog/switch/adafruit/adaf_3cfcf5/README.md) | IC1 CH443K (unmatched) |
| [B9 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [switch](../../navigation/functional_block/analog/switch/README.md) / [adafruit](../../navigation/functional_block/analog/switch/adafruit/README.md) / [adaf_3cfcf5_b9](../../navigation/functional_block/analog/switch/adafruit/adaf_3cfcf5_b9/README.md) | IC2 CH443K (unmatched) |
| [B10 · Transistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [adafruit](../../navigation/functional_block/analog/transistor/adafruit/README.md) / [adaf_3cfcf5](../../navigation/functional_block/analog/transistor/adafruit/adaf_3cfcf5/README.md) | T3 PMOSSOT23 (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Port 1 and reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_bd018a_b8](../../navigation/functional_block/connector/header/adafruit/adaf_bd018a_b8/README.md) | [J1 CONN_07NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |
| [B12 · Digital I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_3cfcf5](../../navigation/functional_block/connector/header/adafruit/adaf_3cfcf5/README.md) | [J2 CONN_07NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |
| [B13 · Digital I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_3cfcf5_b13](../../navigation/functional_block/connector/header/adafruit/adaf_3cfcf5_b13/README.md) | [JP1 PINHD-1X3](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B14 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [adafruit](../../navigation/functional_block/connector/usb/adafruit/README.md) / [adaf_3cfcf5](../../navigation/functional_block/connector/usb/adafruit/adaf_3cfcf5/README.md) | USB3 292303-1 (unmatched) |
| [B15 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [adafruit](../../navigation/functional_block/connector/usb/adafruit/README.md) / [adaf_3cfcf5_b15](../../navigation/functional_block/connector/usb/adafruit/adaf_3cfcf5_b15/README.md) | USB5 292303-1 (unmatched) |
| [B16 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [adafruit](../../navigation/functional_block/connector/usb/adafruit/README.md) / [adaf_3cfcf5_b16](../../navigation/functional_block/connector/usb/adafruit/adaf_3cfcf5_b16/README.md) | [USB1 ZX62-B-5PA](https://oom.lt/electronic_connector_micro_usb_surface_mount_9_pin_rocketscream_micro_usb) |
| [B17 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [adafruit](../../navigation/functional_block/connector/usb/adafruit/README.md) / [adaf_3cfcf5_b17](../../navigation/functional_block/connector/usb/adafruit/adaf_3cfcf5_b17/README.md) | [USB2 ZX62-B-5PA](https://oom.lt/electronic_connector_micro_usb_surface_mount_9_pin_rocketscream_micro_usb) |
| [B18 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [adafruit](../../navigation/functional_block/connector/usb/adafruit/README.md) / [adaf_3cfcf5_b18](../../navigation/functional_block/connector/usb/adafruit/adaf_3cfcf5_b18/README.md) | [USB4 ZX62-B-5PA](https://oom.lt/electronic_connector_micro_usb_surface_mount_9_pin_rocketscream_micro_usb) |

### Logic blocks

| Circuit and taxonomy | Components |
|---|---|
| [B19 · And gate](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [and_gate](../../navigation/functional_block/logic/and_gate/README.md) / [adafruit](../../navigation/functional_block/logic/and_gate/adafruit/README.md) / [adaf_3cfcf5](../../navigation/functional_block/logic/and_gate/adafruit/adaf_3cfcf5/README.md) | IC3 74AHCT1G08DCK (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_52a5d4](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_52a5d4/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B21 · Load switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [load_switch](../../navigation/functional_block/power_supply/load_switch/README.md) / [adafruit](../../navigation/functional_block/power_supply/load_switch/adafruit/README.md) / [adaf_3cfcf5](../../navigation/functional_block/power_supply/load_switch/adafruit/adaf_3cfcf5/README.md) | T1 PMOSSOT23 (unmatched) |
| [B22 · Load switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [load_switch](../../navigation/functional_block/power_supply/load_switch/README.md) / [adafruit](../../navigation/functional_block/power_supply/load_switch/adafruit/README.md) / [adaf_3cfcf5_b22](../../navigation/functional_block/power_supply/load_switch/adafruit/adaf_3cfcf5_b22/README.md) | T2 PMOSSOT23 (unmatched) |

### Protection blocks

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Overcurrent](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [adafruit](../../navigation/functional_block/protection/overcurrent/adafruit/README.md) / [adaf_3cfcf5](../../navigation/functional_block/protection/overcurrent/adafruit/adaf_3cfcf5/README.md) | [F1 PTCFUSE-1206](https://oom.lt/electronic_fuse_1206_resettable) |
| [B24 · Overcurrent](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [adafruit](../../navigation/functional_block/protection/overcurrent/adafruit/README.md) / [adaf_3cfcf5_b24](../../navigation/functional_block/protection/overcurrent/adafruit/adaf_3cfcf5_b24/README.md) | [F2 PTCFUSE-1206](https://oom.lt/electronic_fuse_1206_resettable) |
| [B25 · Overcurrent](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [adafruit](../../navigation/functional_block/protection/overcurrent/adafruit/README.md) / [adaf_3cfcf5_b25](../../navigation/functional_block/protection/overcurrent/adafruit/adaf_3cfcf5_b25/README.md) | [F3 PTCFUSE-1206](https://oom.lt/electronic_fuse_1206_resettable) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B26 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_3cfcf5](../../navigation/functional_block/test/contact/adafruit/adaf_3cfcf5/README.md) | TP1 TEST-POINT3X4 (unmatched) |
| [B27 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3cfcf5&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_3cfcf5_b27](../../navigation/functional_block/test/contact/adafruit/adaf_3cfcf5_b27/README.md) | TP2 TEST-POINT3X4 (unmatched) |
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
