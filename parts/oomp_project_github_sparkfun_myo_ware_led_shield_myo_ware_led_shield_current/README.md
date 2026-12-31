# Hardware/MyoWare_LED_Shield

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sparkfun_myo_ware_led_shield_myo_ware_led_shield_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sparkfun_myo_ware_led_shield_myo_ware_led_shield_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [Schematic sheets](oomp_normalized/presentation/images/schematic.svg) · [Bare STEP](oomp_normalized/oomp/bare.step) · [Assembly STEP](oomp_normalized/oomp/interface.step) · [DRC](oomp_normalized/oomp/working.kicad.drc) · [ERC](oomp_normalized/oomp/working.kicad.erc) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

[![Studio render with available component models](oomp_normalized/presentation/previews/pcb_studio.webp)](oomp_normalized/presentation/images/pcb_studio.png)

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

| KiCad 3D view | Isometric view |
| :---: | :---: |
| [![KiCad 3D view](oomp_normalized/presentation/previews/pcb_3d_populated.webp)](oomp_normalized/presentation/images/pcb_3d_populated.png) | [![Isometric view](oomp_normalized/presentation/previews/pcb_isometric.webp)](oomp_normalized/presentation/images/pcb_isometric.png) |

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels | Back pin labels |
| :---: | :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) | ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **12 of 17 eligible references (70.6%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 23 other references. The PCB contains 27 footprints. The last render placed 11 component models. Check model coverage for D4, D3, JP4, R1, U1, U2.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D2 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1 | 1 | [`electronic_resistor_0603_6490_ohm`](https://oom.lt/electronic_resistor_0603_6490_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | unmatched |
| R2 | 1 | [`electronic_resistor_0603_7500_ohm`](https://oom.lt/electronic_resistor_0603_7500_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R5 | 2 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D3 | SMA-B500 | LED_BAR_SMD | Component family was inferred, but package size was not. |
| D4 | SMA-B500 | LED_BAR_SMD | Component family was inferred, but package size was not. |
| JP4 | USB_MICROB_PLUGCONN-11752 | USB-B-MICRO-SMD_V03 | Component family was inferred, but package size was not. |
| U1 | MCP73831 | SOT23-5 | No supported OOMP component family could be inferred. |
| U2 | LM391V4 | PLCC20S | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **101 DRC violations** (43 errors and 58 warnings) and **25 unconnected items**. 8 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/sparkfun/MyoWare_LED_Shield)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=444351) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_myo_ware_led_shield_myo_ware_led_shield_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display](../../navigation/board_pattern/display/README.md) / [example_0009](../board_pattern_display/example/example_0009/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Myo Ware LED Shield modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [USB data](../interface_digital_usb/example/example_0101/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0209/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0243/README.md) |

[Led driver](#circuit-1) | [Charger](#circuit-2) | [Activity](#circuit-3) | [Led bar](#circuit-4) | [Capacitor](#circuit-5) | [Power header](#circuit-6) | [Power and data header](#circuit-7) | [USB](#circuit-8) | [VBUS rail bypass](#circuit-9)

<a name="circuit-1"></a>
### Led driver · U2 · LM3914V

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Led driver · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=444351&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [led_driver](../../navigation/functional_block/display/led_driver/README.md) / [lm3914](../../navigation/functional_block/display/led_driver/lm3914/README.md) / [example_0001](../functional_block_display_led_driver_lm3914/example/example_0001/README.md) | U2 LM3914V (unmatched) · [R1 6.49k](https://oom.lt/electronic_resistor_0603_6490_ohm) · [R2 7.5k](https://oom.lt/electronic_resistor_0603_7500_ohm) · MODE0 JUMPER-PAD-2-NC_BY_TRACE (unmatched) |

<a name="circuit-2"></a>
### Charger · U1 · MCP73831

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Charger · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=444351&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [mcp73831](../../navigation/functional_block/battery/charger/mcp73831/README.md) / [example_0045](../functional_block_battery_charger_mcp73831/example/example_0045/README.md) | U1 MCP73831 (unmatched) · [R4 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-3"></a>
### Activity · GREEN · RED

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Activity · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=444351&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0506](../functional_block_indicator_activity/example/example_0506/README.md) | [D2 GREEN](https://oom.lt/electronic_led_0603_green) · [R5 330](https://oom.lt/electronic_resistor_0603_330_ohm) |
| [B4 · Activity · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=444351&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0507](../functional_block_indicator_activity/example/example_0507/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R3 330](https://oom.lt/electronic_resistor_0603_330_ohm) |

<a name="circuit-4"></a>
### Led bar · 2 × SMA-B500

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Led bar · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=444351&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [led_bar](../../navigation/functional_block/display/led_bar/README.md) / [example_0001](../functional_block_display_led_bar/example/example_0001/README.md) | D3 SMA-B500 (unmatched) |
| [B6 · Led bar · D4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=444351&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [led_bar](../../navigation/functional_block/display/led_bar/README.md) / [example_0002](../functional_block_display_led_bar/example/example_0002/README.md) | D4 SMA-B500 (unmatched) |

<a name="circuit-5"></a>
### Capacitor · C2 · 4.7uF

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Capacitor · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=444351&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1012](../functional_block_analog_capacitor/example/example_1012/README.md) | [C2 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |

<a name="circuit-6"></a>
### Power header · JP3 · 2 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Power header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=444351&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1748](../functional_block_connector_header/example/example_1748/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP3 LiPo](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-7"></a>
### Power and data header · 2 × 3 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Power and data header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=444351&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1750](../functional_block_connector_header/example/example_1750/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP1 Power](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B10 · Power and data header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=444351&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1749](../functional_block_connector_header/example/example_1749/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP2 Signal](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |

<a name="circuit-8"></a>
### USB · JP4 · USB_MICROB_PLUGCONN-11752

| Circuit and taxonomy | Components |
|---|---|
| [B11 · USB · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=444351&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0241](../functional_block_connector_usb/example/example_0241/README.md) | JP4 USB_MICROB_PLUGCONN-11752 (unmatched) |

<a name="circuit-9"></a>
### VBUS rail bypass · C1 · 4.7uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B12 · VBUS rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=444351&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1053](../functional_block_power_supply_bypass/example/example_1053/README.md) | [C1 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U2 drives two five-channel LED groups. MODE0 can connect MODE to SHLD_PWR. Check RAW and SIG separately.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

12 blocks · 71 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B8) | Sensor supply | +VS and ground reach the +VS bypass branch. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B9) | Muscle sensor | JP1 exposes RAW and SHLD_PWR. JP2 carries SIG and +VS. Both include return. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B10) | Muscle sensor | JP1 exposes RAW and SHLD_PWR. JP2 carries SIG and +VS. Both include return. |
<!-- catalogue-blocks:end -->
