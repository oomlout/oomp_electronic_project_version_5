# Adafruit PiUART USB C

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

OOMP matched **15 of 18 eligible references (83.3%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 31 other references. The PCB contains 25 footprints. Assembly placement coverage is unavailable. The match total includes 1 mounting hole. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3 | 3 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_yellow`](https://oom.lt/electronic_led_0603_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| ON/OFF0 | 1 | [`electronic_switch_slide_surface_mount_dpdt_e_switch_eg1390b`](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_e_switch_eg1390b) | EG1390 contact map consistent, nominal geometry. Representative family only. | awaiting render |
| R1 | 1 | [`electronic_resistor_array_4_x_0603_convex_5100_ohm_8_pin`](https://oom.lt/electronic_resistor_array_4_x_0603_convex_5100_ohm_8_pin) | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | awaiting render |
| R2, R5 | 2 | [`electronic_resistor_0603_47000_ohm`](https://oom.lt/electronic_resistor_0603_47000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_5100_ohm`](https://oom.lt/electronic_resistor_0603_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_20000_ohm`](https://oom.lt/electronic_resistor_0603_20000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U1 | 1 | [`electronic_ic_interface_usb_to_uart_qfn_24_silicon_labs_cp2104_f03_gmr`](https://oom.lt/electronic_ic_interface_usb_to_uart_qfn_24_silicon_labs_cp2104_f03_gmr) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| U$18 | 1 | [`mechanical_mounting_hole_3_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_3_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| T2 | DMG3415U | SOT-23 | No supported OOMP component family could be inferred. |
| U$9 | RASPBERRYPI_2X5 | RASPBERRYPI_2X5_THMSMT | No supported OOMP component family could be inferred. |
| X2 | USB_C | USB_C_CUSB31-CFM2AX-01-X | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-PiUART-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d8397) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_pi_uart_pcb_adafruit_pi_uart_usb_c_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [usb_uart](../../navigation/board_pattern/interface/usb_uart/README.md) / [example_0012](../board_pattern_interface_usb_uart/example/example_0012/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit Pi UART USB C modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [UART](../interface_digital_uart/example/example_0027/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0037/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0044/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0043/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Load switch](#circuit-1) | [Resistor network](#circuit-2) | [Indicator](#circuit-3) | [Capacitor](#circuit-4) | [Rail bias](#circuit-5) | [Usb uart](#circuit-6) | [Raspberry pi](#circuit-7) | [USB](#circuit-8) | [Status](#circuit-9) | [VBUS rail bypass](#circuit-10)

<a name="circuit-1"></a>
### Load switch · T2 · DMG3415U

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Load switch · T2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d8397&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [load_switch](../../navigation/functional_block/power_supply/load_switch/README.md) / [example_0001](../functional_block_power_supply_load_switch/example/example_0001/README.md) | T2 DMG3415U (unmatched) · [ON/OFF0 EG1390](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_e_switch_eg1390b) · SJ1 SOLDERJUMPERCLOSED (unmatched) |

<a name="circuit-2"></a>
### Resistor network · R1 · 5.1K

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Resistor network · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d8397&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0016](../functional_block_configuration_resistor_network/example/example_0016/README.md) | [R1 5.1K](https://oom.lt/electronic_resistor_array_4_x_0603_convex_5100_ohm_8_pin) |

<a name="circuit-3"></a>
### Indicator · D3 · GREEN

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d8397&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0006](../functional_block_indicator_status_power/example/example_0006/README.md) | [D3 GREEN](https://oom.lt/electronic_led_0603_green) · [R2 47K](https://oom.lt/electronic_resistor_0603_47000_ohm) |

<a name="circuit-4"></a>
### Capacitor · C1 · 10uF

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Capacitor · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d8397&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0024](../functional_block_analog_capacitor/example/example_0024/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-5"></a>
### Rail bias · 20K · 47K + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Rail bias · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d8397&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0031](../functional_block_analog_rail_bias/example/example_0031/README.md) | [R6 20K](https://oom.lt/electronic_resistor_0603_20000_ohm) |
| [B6 · Rail bias · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d8397&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0032](../functional_block_analog_rail_bias/example/example_0032/README.md) | [R5 47K](https://oom.lt/electronic_resistor_0603_47000_ohm) |
| [B7 · Rail bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d8397&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0033](../functional_block_analog_rail_bias/example/example_0033/README.md) | [R3 5.1K](https://oom.lt/electronic_resistor_0603_5100_ohm) |

<a name="circuit-6"></a>
### Usb uart · U1 · CP2104

A USB-to-UART bridge connects a computer to a serial data interface.

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Usb uart · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d8397&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [cp2104](../../navigation/functional_block/communication/usb_uart/cp2104/README.md) / [example_0001](../functional_block_communication_usb_uart_cp2104/example/example_0001/README.md)<br>↳ Local bypass · C3 10uF · 3.3V to GND (inferred, 1.58 mm) | [U1 CP2104](https://oom.lt/electronic_ic_interface_usb_to_uart_qfn_24_silicon_labs_cp2104_f03_gmr) |
| [B15 · Local bypass for U1 (inferred) · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d8397&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0671](../functional_block_power_supply_bypass/example/example_0671/README.md) | [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-7"></a>
### Raspberry pi · U$9 · RASPBERRYPI_2X5

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Raspberry pi · U$9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d8397&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [raspberry_pi](../../navigation/functional_block/connector/raspberry_pi/README.md) / [example_0001](../functional_block_connector_raspberry_pi/example/example_0001/README.md) | U$9 RASPBERRYPI_2X5 (unmatched) |

<a name="circuit-8"></a>
### USB · X2 · USB_C

| Circuit and taxonomy | Components |
|---|---|
| [B10 · USB · X2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d8397&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0009](../functional_block_connector_usb/example/example_0009/README.md) | X2 USB_C (unmatched) |

<a name="circuit-9"></a>
### Status · RED · YELLOW

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Status · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d8397&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0107](../functional_block_indicator_status/example/example_0107/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) |
| [B12 · Status · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d8397&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0108](../functional_block_indicator_status/example/example_0108/README.md) | [D2 YELLOW](https://oom.lt/electronic_led_0603_yellow) |

<a name="circuit-10"></a>
### VBUS rail bypass · 0.1uF · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B13 · VBUS rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d8397&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0049](../functional_block_power_supply_bypass/example/example_0049/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B14 · VBUS rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d8397&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0239](../functional_block_power_supply_bypass/example/example_0239/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U1 TXD reaches Pi RXD and conversely. T2 switches VBUS to VIN and SJ1 links VIN to Pi supply. R1 also carries a CC return.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

15 blocks · 98 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
