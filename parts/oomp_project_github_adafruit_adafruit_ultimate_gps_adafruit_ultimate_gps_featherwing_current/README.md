# Adafruit Ultimate GPS Featherwing

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_ultimate_gps_adafruit_ultimate_gps_featherwing_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_ultimate_gps_adafruit_ultimate_gps_featherwing_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **10 of 16 eligible references (62.5%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 19 other references. The PCB contains 25 footprints. The last render placed 8 component models. Check model coverage for MS1, U1, LED1, X1, FB1, B1, SW1, Q1.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED1 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1 | 1 | [`electronic_resistor_0805_470_ohm`](https://oom.lt/electronic_resistor_0805_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2 | 1 | [`electronic_resistor_0805_100000_ohm`](https://oom.lt/electronic_resistor_0805_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| SW1 | 1 | [`electronic_switch_tactile_surface_mount_ck_kmr221nglfs`](https://oom.lt/electronic_switch_tactile_surface_mount_ck_kmr221nglfs) | KMR2 contact map consistent, probable geometry. Representative family only. | unmatched |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| B1 | CR1220 | CR1220-2 | No supported OOMP component family could be inferred. |
| FB1 | Ferrite | 0805-NO | The component value could not be normalized into an OOMP ID. |
| MS1 | FEATHERWING | FEATHERWING | No supported OOMP component family could be inferred. |
| Q1 | DMG3415U-7 | SOT23-WIDE | Component family was inferred, but package size was not. |
| U1 | FGPMMOPA6H | FGPMMOPA6H | No supported OOMP component family could be inferred. |
| X1 | uFL | U.FL | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **257 DRC violations** (58 errors and 199 warnings) and **17 unconnected items**. 8 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-Ultimate-GPS)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b55c3) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_ultimate_gps_adafruit_ultimate_gps_featherwing_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [gnss](../../navigation/board_pattern/gnss/README.md) / [example_0011](../board_pattern_gnss/example/example_0011/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit Ultimate GPS Featherwing modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0250/README.md) · [SPI](../interface_digital_spi/example/example_0103/README.md) · [UART](../interface_digital_uart/example/example_0128/README.md) |
| [Form factor](../form_factor/README.md) | [FeatherWing](../form_factor_feather_wing/example/example_0010/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0184/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0215/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0080/README.md) |

[Activity](#circuit-1) | [Capacitor](#circuit-2) | [Rail bias](#circuit-3) | [Transistor](#circuit-4) | [Coin cell](#circuit-5) | [Gps](#circuit-6) | [Strap](#circuit-7) | [Contact](#circuit-8) | [Power and data header](#circuit-9) | [Power and data header](#circuit-10) | [UART header](#circuit-11) | [Data only header](#circuit-12) | [Switch](#circuit-13) | [3.3V rail bypass](#circuit-14) | [Ferrite](#circuit-15) | [Test contacts](#circuit-16)

<a name="circuit-1"></a>
### Activity · LED1 · RED

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Activity · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b55c3&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0179](../functional_block_indicator_activity/example/example_0179/README.md) | [LED1 RED](https://oom.lt/electronic_led_0805_red) · [R1 470 ohm](https://oom.lt/electronic_resistor_0805_470_ohm) |

<a name="circuit-2"></a>
### Capacitor · C1 · 0.1uF

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Capacitor · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b55c3&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0254](../functional_block_analog_capacitor/example/example_0254/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |

<a name="circuit-3"></a>
### Rail bias · R2 · 100K

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Rail bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b55c3&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0348](../functional_block_analog_rail_bias/example/example_0348/README.md) | [R2 100K](https://oom.lt/electronic_resistor_0805_100000_ohm) |

<a name="circuit-4"></a>
### Transistor · Q1 · DMG3415U-7 

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Transistor · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b55c3&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [example_0034](../functional_block_analog_transistor/example/example_0034/README.md) | Q1 DMG3415U-7  (unmatched) |

<a name="circuit-5"></a>
### Coin cell · B1 · CR1220

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Coin cell · B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b55c3&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [coin_cell](../../navigation/functional_block/battery/coin_cell/README.md) / [example_0012](../functional_block_battery_coin_cell/example/example_0012/README.md) | B1 CR1220 (unmatched) |

<a name="circuit-6"></a>
### Gps · U1 · FGPMMOPA6H

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Gps · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b55c3&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [gps](../../navigation/functional_block/communication/gps/README.md) / [example_0002](../functional_block_communication_gps/example/example_0002/README.md) | U1 FGPMMOPA6H (unmatched) |

<a name="circuit-7"></a>
### Strap · 2 × SOLDERJUMPERCLOSED · SOLDERJUMPER

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Strap · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b55c3&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0094](../functional_block_configuration_strap/example/example_0094/README.md) | SJ1 SOLDERJUMPER (unmatched) |
| [B8 · Strap · SJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b55c3&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0095](../functional_block_configuration_strap/example/example_0095/README.md) | SJ2 SOLDERJUMPERCLOSED (unmatched) |
| [B9 · Strap · SJ3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b55c3&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0096](../functional_block_configuration_strap/example/example_0096/README.md) | SJ3 SOLDERJUMPERCLOSED (unmatched) |

<a name="circuit-8"></a>
### Contact · X1 · uFL

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Contact · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b55c3&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0044](../functional_block_connector_contact/example/example_0044/README.md) | X1 uFL (unmatched) |

<a name="circuit-9"></a>
### Power and data header · MS1 · 30 pads

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Power and data header · MS1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b55c3&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [feather](../../navigation/functional_block/connector/feather/README.md) / [example_0006](../functional_block_connector_feather/example/example_0006/README.md)<br>MS1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) | MS1 FEATHERWING (unmatched) |

<a name="circuit-10"></a>
### Power and data header · JP4 · 10 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Power and data header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b55c3&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0339](../functional_block_connector_header/example/example_0339/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP4 HEADER-1X10ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |

<a name="circuit-11"></a>
### UART header · JP3 · 2 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B13 · UART header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b55c3&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0340](../functional_block_connector_header/example/example_0340/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [JP3 HEADER-1X2ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-12"></a>
### Data only header · 4 pads · 2.54 mm · 5 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Data only header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b55c3&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0341](../functional_block_connector_header/example/example_0341/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP1 HEADER-1X4ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B15 · Data only header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b55c3&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0342](../functional_block_connector_header/example/example_0342/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP2 HEADER-1X570MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |

<a name="circuit-13"></a>
### Switch · SW1 · KMR2

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Switch · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b55c3&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0124](../functional_block_input_switch/example/example_0124/README.md) | [SW1 KMR2](https://oom.lt/electronic_switch_tactile_surface_mount_ck_kmr221nglfs) |

<a name="circuit-14"></a>
### 3.3V rail bypass · C2 · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B17 · 3.3V rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b55c3&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0671](../functional_block_power_supply_bypass/example/example_0671/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-15"></a>
### Ferrite · FB1 · Ferrite

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Ferrite · FB1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b55c3&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [ferrite](../../navigation/functional_block/power_supply/ferrite/README.md) / [example_0051](../functional_block_power_supply_ferrite/example/example_0051/README.md) | FB1 Ferrite (unmatched) |

<a name="circuit-16"></a>
### Test contacts · TP1 · TESTPOINTROUND1.5MM

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b55c3&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0248](../functional_block_test_contact/example/example_0248/README.md) | TP1 TESTPOINTROUND1.5MM (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

SJ2 and SJ3 cross GPS TX/RX to the Feather. SJ1 links reset. Q1 switches the receiver supply and B1 provides backup. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

19 blocks · 100 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [MS1](oomp_normalized/presentation/functional_blocks.html#B11) | Feather GPS serial | SJ2 and SJ3 cross the receiver and Feather serial lines. SJ1 links reset. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B12) | Host breakout | A0–5 reach the host. Check the shared pin labels before bus use. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B13) | Serial access | Receiver TX and RX reach SJ2 and SJ3. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B14) | GPS status | 1PPS, FIX, ENABLE and receiver reset reach the control branches. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B15) | Host breakout | MS1 GPIO11–13 share the row with USB and enable. |
<!-- catalogue-blocks:end -->
