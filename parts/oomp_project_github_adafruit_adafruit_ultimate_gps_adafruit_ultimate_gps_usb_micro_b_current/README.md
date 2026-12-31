# Adafruit Ultimate GPS USB Micro B

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_ultimate_gps_adafruit_ultimate_gps_usb_micro_b_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_ultimate_gps_adafruit_ultimate_gps_usb_micro_b_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **21 of 26 eligible references (80.8%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 26 other references. The PCB contains 31 footprints. The last render placed 11 component models. Check model coverage for LED1, X1, FB1, U2, D2, U1, U$20, U3, D4, D3, B1. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C7 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C3, C4, C5, C6 | 5 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D3, D4 | 2 | [`electronic_led_0805_yellow`](https://oom.lt/electronic_led_0805_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED1 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1, R4, R5 | 3 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U3 | 1 | [`electronic_ic_interface_usb_to_uart_qfn_24_silicon_labs_cp2104_f03_gmr`](https://oom.lt/electronic_ic_interface_usb_to_uart_qfn_24_silicon_labs_cp2104_f03_gmr) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |
| U$8, U$9, U$35, U$36 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| U$20 | 1 | [`electronic_connector_u_fl_surface_mount_i_pex_u_fl_r_smt_1`](https://oom.lt/electronic_connector_u_fl_surface_mount_i_pex_u_fl_r_smt_1) | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| X1 | 1 | [`electronic_connector_micro_usb_surface_mount_5_pin_right_angle_4ucon_20329`](https://oom.lt/electronic_connector_micro_usb_surface_mount_5_pin_right_angle_4ucon_20329) | 4UCONN-20329 contact map consistent, probable geometry. Representative family only. | unmatched |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| B1 | CR1220 | CR1220 | No supported OOMP component family could be inferred. |
| D2 | CUS520 | SOD-323 | Component family was inferred, but package size was not. |
| FB1 | Ferrite | 0805-NO | The component value could not be normalized into an OOMP ID. |
| U1 | FGPMMOPA6H | FGPMMOPA6H | No supported OOMP component family could be inferred. |
| U2 | AP2112-3.3K | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **121 DRC violations** (22 errors and 99 warnings) and **83 unconnected items**. 11 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-Ultimate-GPS)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=300ec9) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_ultimate_gps_adafruit_ultimate_gps_usb_micro_b_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [gnss](../../navigation/board_pattern/gnss/README.md) / [example_0008](../board_pattern_gnss/example/example_0008/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit Ultimate GPS USB Micro B modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [UART](../interface_digital_uart/example/example_0098/README.md) · [USB data](../interface_digital_usb/example/example_0067/README.md) |
| [Component role](../component_role/README.md) | [USB receptacle](../component_role_connector_usb_receptacle/example/example_0054/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0146/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0171/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0111/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0178/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0150/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Backup](#circuit-1) | [Activity](#circuit-2) | [Linear regulator](#circuit-3) | [Capacitor](#circuit-4) | [Gnss](#circuit-5) | [Usb uart](#circuit-6) | [Coaxial](#circuit-7) | [USB header](#circuit-8) | [USB](#circuit-9) | [VBUS rail bypass](#circuit-10) | [Ferrite](#circuit-11)

<a name="circuit-1"></a>
### Backup · B1 · CR1220

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Backup · B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=300ec9&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [backup](../../navigation/functional_block/battery/backup/README.md) / [example_0002](../functional_block_battery_backup/example/example_0002/README.md) | B1 CR1220 (unmatched) · D2 CUS520 (unmatched) |

<a name="circuit-2"></a>
### Activity · 2 × YELLOW · RED

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Activity · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=300ec9&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0125](../functional_block_indicator_activity/example/example_0125/README.md) | [LED1 RED](https://oom.lt/electronic_led_0805_red) · [R1 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B3 · Activity · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=300ec9&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0067](../functional_block_indicator_activity/example/example_0067/README.md) | [D3 YELLOW](https://oom.lt/electronic_led_0805_yellow) · [R4 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B4 · Activity · D4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=300ec9&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0068](../functional_block_indicator_activity/example/example_0068/README.md) | [D4 YELLOW](https://oom.lt/electronic_led_0805_yellow) · [R5 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-3"></a>
### Linear regulator · U2 · AP2112-3.3K

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=300ec9&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112](../../navigation/functional_block/power_supply/linear_regulator/ap2112/README.md) / [example_0019](../functional_block_power_supply_linear_regulator_ap2112/example/example_0019/README.md)<br>↳ Input bypass · C3 10uF · VBUS to GND<br>↳ Input bypass · C7 0.1uF · VBUS to GND | U2 AP2112-3.3K (unmatched) · [C7 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-4"></a>
### Capacitor · 2 × 10uF

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Capacitor · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=300ec9&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0177](../functional_block_analog_capacitor/example/example_0177/README.md) | [C4 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B7 · Capacitor · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=300ec9&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0178](../functional_block_analog_capacitor/example/example_0178/README.md) | [C6 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-5"></a>
### Gnss · U1 · FGPMMOPA6H

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Gnss · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=300ec9&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [gnss](../../navigation/functional_block/communication/gnss/README.md) / [fgpmmopa6h](../../navigation/functional_block/communication/gnss/fgpmmopa6h/README.md) / [example_0001](../functional_block_communication_gnss_fgpmmopa6h/example/example_0001/README.md)<br>↳ Local bypass · C1 0.1uF · 3.3V to GND (inferred, 2.04 mm)<br>↳ Local bypass · C2 10uF · 3.3V to GND (inferred, 2.80 mm) | U1 FGPMMOPA6H (unmatched) |
| [B13 · Local bypass for U1 (inferred) · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=300ec9&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0624](../functional_block_power_supply_bypass/example/example_0624/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B14 · Local bypass for U1 (inferred) · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=300ec9&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0671](../functional_block_power_supply_bypass/example/example_0671/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-6"></a>
### Usb uart · U3 · CP2104

A USB-to-UART bridge connects a computer to a serial data interface.

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Usb uart · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=300ec9&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [cp2104](../../navigation/functional_block/communication/usb_uart/cp2104/README.md) / [example_0002](../functional_block_communication_usb_uart_cp2104/example/example_0002/README.md) | [U3 CP2104](https://oom.lt/electronic_ic_interface_usb_to_uart_qfn_24_silicon_labs_cp2104_f03_gmr) |

<a name="circuit-7"></a>
### Coaxial · U$20 · U.FL

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Coaxial · U$20](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=300ec9&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [coaxial](../../navigation/functional_block/connector/coaxial/README.md) / [example_0007](../functional_block_connector_coaxial/example/example_0007/README.md) | [U$20 U.FL](https://oom.lt/electronic_connector_u_fl_surface_mount_i_pex_u_fl_r_smt_1) |

<a name="circuit-8"></a>
### USB header · JP1 · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B11 · USB header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=300ec9&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0443](../functional_block_connector_header/example/example_0443/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [header](../../navigation/functional_block/connector/usb/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/usb/header/2_54_mm/README.md) | [JP1 HEADER-1X4ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-9"></a>
### USB · X1 · 20329

| Circuit and taxonomy | Components |
|---|---|
| [B12 · USB · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=300ec9&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0028](../functional_block_connector_usb/example/example_0028/README.md) | [X1 20329](https://oom.lt/electronic_connector_micro_usb_surface_mount_5_pin_right_angle_4ucon_20329) |

<a name="circuit-10"></a>
### VBUS rail bypass · C5 · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B15 · VBUS rail bypass · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=300ec9&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0239](../functional_block_power_supply_bypass/example/example_0239/README.md) | [C5 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-11"></a>
### Ferrite · FB1 · Ferrite

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Ferrite · FB1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=300ec9&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [ferrite](../../navigation/functional_block/power_supply/ferrite/README.md) / [example_0029](../functional_block_power_supply_ferrite/example/example_0029/README.md) | FB1 Ferrite (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U1 EX_ANT reaches U$20. U3 TXD feeds GPS_RX, RXD takes GPS_TX and RI receives 1PPS. U3 senses VBUS directly.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

16 blocks · 101 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
