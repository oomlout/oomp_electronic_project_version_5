# Adafruit Bluefruit LE USB Friend

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_bluefruit_le_usb_friend_and_sniffer_pcb_adafruit_bluefruit_le_usb_friend_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_bluefruit_le_usb_friend_and_sniffer_pcb_adafruit_bluefruit_le_usb_friend_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **16 of 22 eligible references (72.7%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 51 other references. The PCB contains 44 footprints. The last render placed 11 component models. Check model coverage for SW1, U2, X2, LED4, LED1, X1, LED3, U1, LED2, SW2, Y1.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3, C4 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED1 | 1 | [`electronic_led_0805_yellow`](https://oom.lt/electronic_led_0805_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| LED2 | 1 | [`electronic_led_0805_green`](https://oom.lt/electronic_led_0805_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| LED3 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| LED4 | 1 | [`electronic_led_0805_blue`](https://oom.lt/electronic_led_0805_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1, R2, R3, R7 | 4 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4 | 1 | [`electronic_resistor_0805_0_ohm`](https://oom.lt/electronic_resistor_0805_0_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5, R6 | 2 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| SW1 | 1 | [`electronic_switch_tactile_surface_mount_ck_kmr221nglfs`](https://oom.lt/electronic_switch_tactile_surface_mount_ck_kmr221nglfs) | KMR2 contact map consistent, nominal geometry. Representative family only. | unmatched |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| SW2 | KMR2 | EG1390 | No supported OOMP component family could be inferred. |
| U1 | nrf51822_32KB | BLE_MODULE_RAYTAC_MDBT40 | No supported OOMP component family could be inferred. |
| U2 | FT231XQ-x | QFN20_4MM | No supported OOMP component family could be inferred. |
| X1 | USB A | USB_A-THM | No supported OOMP component family could be inferred. |
| X2 | 20317 | 2X05_1.27MM_BOX_POSTS | No supported OOMP component family could be inferred. |
| Y1 | DNC | CRYSTAL_CYL_2X6MM_SMT | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **186 DRC violations** (17 errors and 169 warnings) and **24 unconnected items**. 11 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-Bluefruit-LE-USB-Friend-and-Sniffer-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=764437) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_bluefruit_le_usb_friend_and_sniffer_pcb_adafruit_bluefruit_le_usb_friend_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [radio](../../navigation/board_pattern/radio/README.md) / [bluetooth](../../navigation/board_pattern/radio/bluetooth/README.md) / [example_0009](../board_pattern_radio_bluetooth/example/example_0009/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit Bluefruit LE USB Friend modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [UART](../interface_digital_uart/example/example_0249/README.md) · [SWD](../interface_programming_swd/example/example_0067/README.md) |
| [Connector standard](../connector_standard/README.md) | [Cortex debug](../connector_standard_programming_cortex_debug/example/example_0029/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0378/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0422/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0430/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Activity](#circuit-1) | [Capacitor](#circuit-2) | [Rail bias](#circuit-3) | [Crystal option](#circuit-4) | [Radio](#circuit-5) | [Usb uart](#circuit-6) | [USB](#circuit-7) | [Switch](#circuit-8) | [3.3V rail bypass](#circuit-9) | [Debug port](#circuit-10)

<a name="circuit-1"></a>
### Activity · BLUE · GREEN + 2 more

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Activity · LED4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=764437&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0162](../functional_block_indicator_activity/example/example_0162/README.md) | [LED4 BLUE](https://oom.lt/electronic_led_0805_blue) · [R7 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |
| [B2 · Activity · LED2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=764437&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0163](../functional_block_indicator_activity/example/example_0163/README.md) | [LED2 GREEN](https://oom.lt/electronic_led_0805_green) · [R2 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |
| [B3 · Activity · LED3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=764437&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0164](../functional_block_indicator_activity/example/example_0164/README.md) | [LED3 RED](https://oom.lt/electronic_led_0805_red) · [R3 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |
| [B4 · Activity · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=764437&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0165](../functional_block_indicator_activity/example/example_0165/README.md) | [LED1 YELLOW](https://oom.lt/electronic_led_0805_yellow) · [R1 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |

<a name="circuit-2"></a>
### Capacitor · C2 · 1uF

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Capacitor · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=764437&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0237](../functional_block_analog_capacitor/example/example_0237/README.md) | [C2 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |

<a name="circuit-3"></a>
### Rail bias · 2 × 10K · 0

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Rail bias · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=764437&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0328](../functional_block_analog_rail_bias/example/example_0328/README.md) | [R4 0](https://oom.lt/electronic_resistor_0805_0_ohm) |
| [B7 · Rail bias · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=764437&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0329](../functional_block_analog_rail_bias/example/example_0329/README.md) | [R5 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B8 · Rail bias · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=764437&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0330](../functional_block_analog_rail_bias/example/example_0330/README.md) | [R6 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

<a name="circuit-4"></a>
### Crystal option · Y1 · DNC

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Crystal option · Y1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=764437&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal_option](../../navigation/functional_block/clock/crystal_option/README.md) / [example_0002](../functional_block_clock_crystal_option/example/example_0002/README.md) | Y1 DNC (unmatched) |

<a name="circuit-5"></a>
### Radio · U1 · nrf51822_32KB

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Radio · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=764437&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [mdbt40](../../navigation/functional_block/communication/radio/mdbt40/README.md) / [example_0003](../functional_block_communication_radio_mdbt40/example/example_0003/README.md)<br>↳ Local bypass · C1 1uF · 3.3V to GND (inferred, 2.42 mm) | U1 nrf51822_32KB (unmatched) |
| [B17 · Local bypass for U1 (inferred) · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=764437&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0474](../functional_block_power_supply_bypass/example/example_0474/README.md) | [C1 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |

<a name="circuit-6"></a>
### Usb uart · U2 · FT231XQ-x 

A USB-to-UART bridge connects a computer to a serial data interface.

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Usb uart · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=764437&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [ft231](../../navigation/functional_block/communication/usb_uart/ft231/README.md) / [example_0002](../functional_block_communication_usb_uart_ft231/example/example_0002/README.md)<br>↳ Local bypass · C3 10uF · 5.0V to GND (inferred, 2.24 mm) | U2 FT231XQ-x  (unmatched) |
| [B15 · Local bypass for U2 (inferred) · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=764437&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0472](../functional_block_power_supply_bypass/example/example_0472/README.md) | [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-7"></a>
### USB · X1 · USB A

| Circuit and taxonomy | Components |
|---|---|
| [B12 · USB · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=764437&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0083](../functional_block_connector_usb/example/example_0083/README.md) | X1 USB A (unmatched) |

<a name="circuit-8"></a>
### Switch · 2 × KMR2

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Switch · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=764437&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0183](../functional_block_input_switch/example/example_0183/README.md) | [SW1 KMR2](https://oom.lt/electronic_switch_tactile_surface_mount_ck_kmr221nglfs) |
| [B14 · Switch · SW2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=764437&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0184](../functional_block_input_switch/example/example_0184/README.md) | SW2 KMR2 (unmatched) |

<a name="circuit-9"></a>
### 3.3V rail bypass · C4 · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B16 · 3.3V rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=764437&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0473](../functional_block_power_supply_bypass/example/example_0473/README.md) | [C4 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-10"></a>
### Debug port · X2 · 20317

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Debug port · X2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=764437&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debug_port](../../navigation/functional_block/programming/debug_port/README.md) / [example_0005](../functional_block_programming_debug_port/example/example_0005/README.md) | X2 20317 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Bridge TXD and RTS reach RXD and CTS on the module side. Y1 is marked DNC. X2 exposes SWDIO and SWCLK. Verify SW2 part identity against its DPDT contacts.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

18 blocks · 119 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
