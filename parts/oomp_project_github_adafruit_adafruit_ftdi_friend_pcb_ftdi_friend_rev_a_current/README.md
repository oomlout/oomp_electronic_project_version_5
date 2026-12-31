# Adafruit FTDI Friend Rev A

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_ftdi_friend_pcb_ftdi_friend_rev_a_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_ftdi_friend_pcb_ftdi_friend_rev_a_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **10 of 12 eligible references (83.3%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 21 other references. The PCB contains 21 footprints. The last render placed 7 component models. Check model coverage for IC1, CN1, TX0, RX0, C1.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2, C3 | 2 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| FTDI0 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| IC1 | 1 | [`electronic_ic_interface_usb_to_uart_ssop_28_ftdi_ft232rl_reel`](https://oom.lt/electronic_ic_interface_usb_to_uart_ssop_28_ftdi_ft232rl_reel) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |
| R1, R5 | 2 | [`electronic_resistor_0805_10_ohm`](https://oom.lt/electronic_resistor_0805_10_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R3 | 2 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| RX0 | 1 | [`electronic_led_0805_green`](https://oom.lt/electronic_led_0805_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| TX0 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 10uF | A_3216-18R | The exact normalized component is not present in the OOMP parts directory. |
| CN1 | MINIB | USB-MINIB | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **52 DRC violations** (34 errors and 18 warnings) and **9 unconnected items**. 5 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit_FTDI-Friend-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75c7ec) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_ftdi_friend_pcb_ftdi_friend_rev_a_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [usb_uart](../../navigation/board_pattern/interface/usb_uart/README.md) / [example_0004](../board_pattern_interface_usb_uart/example/example_0004/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="FTDI Friend Rev A modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [UART](../interface_digital_uart/example/example_0247/README.md) |
| [Component role](../component_role/README.md) | [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0428/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Uart handshake](#circuit-1) | [Supply select](#circuit-2) | [Logic supply](#circuit-3) | [Activity](#circuit-4) | [Uart](#circuit-5) | [Usb uart](#circuit-6) | [UART header](#circuit-7) | [USB](#circuit-8) | [+3V3 rail bypass](#circuit-9) | [+5V rail bypass](#circuit-10)

<a name="circuit-1"></a>
### Uart handshake · SJ3 · SJ

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Uart handshake · SJ3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75c7ec&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [uart_handshake](../../navigation/functional_block/configuration/uart_handshake/README.md) / [example_0001](../functional_block_configuration_uart_handshake/example/example_0001/README.md) | SJ3 SJ (unmatched) · SJ6 SJ (unmatched) · [R1 10](https://oom.lt/electronic_resistor_0805_10_ohm) |

<a name="circuit-2"></a>
### Supply select · SJ1 · SJ

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Supply select · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75c7ec&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [supply_select](../../navigation/functional_block/configuration/supply_select/README.md) / [example_0003](../functional_block_configuration_supply_select/example/example_0003/README.md) | SJ1 SJ (unmatched) · SJ4 SJ (unmatched) |

<a name="circuit-3"></a>
### Logic supply · SJ2 · SJ

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Logic supply · SJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75c7ec&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [logic_supply](../../navigation/functional_block/configuration/logic_supply/README.md) / [example_0001](../functional_block_configuration_logic_supply/example/example_0001/README.md) | SJ2 SJ (unmatched) · SJ5 SJ (unmatched) |

<a name="circuit-4"></a>
### Activity · Green · Red

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Activity · RX0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75c7ec&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0158](../functional_block_indicator_activity/example/example_0158/README.md) | [RX0 Green](https://oom.lt/electronic_led_0805_green) · [R2 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |
| [B5 · Activity · TX0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75c7ec&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0159](../functional_block_indicator_activity/example/example_0159/README.md) | [TX0 Red](https://oom.lt/electronic_led_0805_red) · [R3 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |

<a name="circuit-5"></a>
### Uart · R5 · 10

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Uart · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75c7ec&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [uart](../../navigation/functional_block/communication/uart/README.md) / [series_resistor](../../navigation/functional_block/communication/uart/series_resistor/README.md) / [example_0001](../functional_block_communication_uart_series_resistor/example/example_0001/README.md) | [R5 10](https://oom.lt/electronic_resistor_0805_10_ohm) |

<a name="circuit-6"></a>
### Usb uart · IC1 · FT232RL

A USB-to-UART bridge connects a computer to a serial data interface.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Usb uart · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75c7ec&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [ft232](../../navigation/functional_block/communication/usb_uart/ft232/README.md) / [example_0002](../functional_block_communication_usb_uart_ft232/example/example_0002/README.md)<br>↳ Local bypass · C2 0.1uF · +5V to GND (inferred, 2.77 mm) | [IC1 FT232RL](https://oom.lt/electronic_ic_interface_usb_to_uart_ssop_28_ftdi_ft232rl_reel) |
| [B10 · Local bypass for IC1 (inferred) · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75c7ec&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0468](../functional_block_power_supply_bypass/example/example_0468/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |

<a name="circuit-7"></a>
### UART header · FTDI0 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B8 · UART header · FTDI0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75c7ec&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0576](../functional_block_connector_header/example/example_0576/README.md)<br>FTDI0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [FTDI0 PINHD-1X6CB](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-8"></a>
### USB · CN1 · MINIB

| Circuit and taxonomy | Components |
|---|---|
| [B9 · USB · CN1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75c7ec&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0082](../functional_block_connector_usb/example/example_0082/README.md) | CN1 MINIB (unmatched) |

<a name="circuit-9"></a>
### +3V3 rail bypass · C3 · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B11 · +3V3 rail bypass · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75c7ec&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0469](../functional_block_power_supply_bypass/example/example_0469/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |

<a name="circuit-10"></a>
### +5V rail bypass · C1 · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B12 · +5V rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75c7ec&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0470](../functional_block_power_supply_bypass/example/example_0470/README.md) | C1 10uF (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Rev A leaves DCD, DSR and RI unassigned. TXD passes through 10 ohm R5 to TX. RXD reaches RX directly. Jumper settings unknown.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

12 blocks · 67 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
