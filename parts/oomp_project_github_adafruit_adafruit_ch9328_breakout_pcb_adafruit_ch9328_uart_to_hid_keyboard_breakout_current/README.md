# Adafruit CH9328 UART to HID Keyboard Breakout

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

OOMP matched **18 of 21 eligible references (85.7%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 63 other references. The PCB contains 55 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C4 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C6 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0603_220_pico_farad`](https://oom.lt/electronic_capacitor_0603_220_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED2 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED3 | 1 | [`electronic_led_0603_yellow`](https://oom.lt/electronic_led_0603_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R6 | 2 | [`electronic_resistor_0603_5100_ohm`](https://oom.lt/electronic_resistor_0603_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3 | 2 | [`electronic_resistor_0603_22000_ohm`](https://oom.lt/electronic_resistor_0603_22000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$2, U$3, U$6, U$7 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| X1 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_3_pin_jst_sm03b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_3_pin_jst_sm03b_srss_tb) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| X6 | 1 | [`electronic_connector_usb_c_surface_mount_16_pin_korean_hroparts_elec_typec31m12`](https://oom.lt/electronic_connector_usb_c_surface_mount_16_pin_korean_hroparts_elec_typec31m12) | Catalogue order code or supplier number, footprint and pad count agree. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC2 | CH9328_SKINNY | SO16_SKINNY | No supported OOMP component family could be inferred. |
| R5 | 22K Pack | RESPACK_4X0603 | The exact normalized component is not present in the OOMP parts directory. |
| SW2 | DIPSW 4P 1.27mm | DIPSWITCH_4PIN_1.27 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-CH9328-Breakout-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db5d71) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_ch9328_breakout_pcb_adafruit_ch9328_uart_to_hid_keyboard_breakout_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [usb_bridge](../../navigation/board_pattern/interface/usb_bridge/README.md) / [example_0005](../board_pattern_interface_usb_bridge/example/example_0005/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit CH9328 UART to HID Keyboard Breakout modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [USB data](../interface_digital_usb/example/example_0311/README.md) |
| [Component role](../component_role/README.md) | [USB-C CC termination resistor](../component_role_connector_usb_cc_termination_resistor/example/example_0075/README.md) · [USB receptacle](../component_role_connector_usb_receptacle/example/example_0235/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0720/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0800/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0787/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Mode](#circuit-1) | [Activity](#circuit-2) | [Capacitor](#circuit-3) | [Rail bias](#circuit-4) | [Usb hid](#circuit-5) | [Strap](#circuit-6) | [Power and data header](#circuit-7) | [Power and data · JST SH](#circuit-8) | [USB](#circuit-9) | [VCC rail bypass](#circuit-10) | [3.3V rail bypass](#circuit-11) | [+5V rail bypass](#circuit-12) | [Test contacts](#circuit-13)

<a name="circuit-1"></a>
### Mode · SW2 · DIPSW 4P 1.27mm

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Mode · SW2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db5d71&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [mode](../../navigation/functional_block/configuration/mode/README.md) / [example_0036](../functional_block_configuration_mode/example/example_0036/README.md) | SW2 DIPSW 4P 1.27mm (unmatched) · R5 22K Pack (unmatched) |

<a name="circuit-2"></a>
### Activity · RED · YELLOW

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Activity · LED2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db5d71&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0302](../functional_block_indicator_activity/example/example_0302/README.md) | [LED2 RED](https://oom.lt/electronic_led_0603_red) · [R2 22K](https://oom.lt/electronic_resistor_0603_22000_ohm) |
| [B3 · Activity · LED3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db5d71&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0303](../functional_block_indicator_activity/example/example_0303/README.md) | [LED3 YELLOW](https://oom.lt/electronic_led_0603_yellow) · [R3 22K](https://oom.lt/electronic_resistor_0603_22000_ohm) |

<a name="circuit-3"></a>
### Capacitor · C3 · 220pF

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Capacitor · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db5d71&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0483](../functional_block_analog_capacitor/example/example_0483/README.md) | [C3 220pF](https://oom.lt/electronic_capacitor_0603_220_pico_farad) |

<a name="circuit-4"></a>
### Rail bias · 2 × 5.1K

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Rail bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db5d71&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0545](../functional_block_analog_rail_bias/example/example_0545/README.md) | [R1 5.1K](https://oom.lt/electronic_resistor_0603_5100_ohm) |
| [B6 · Rail bias · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db5d71&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0546](../functional_block_analog_rail_bias/example/example_0546/README.md) | [R6 5.1K](https://oom.lt/electronic_resistor_0603_5100_ohm) |

<a name="circuit-5"></a>
### Usb hid · IC2 · CH9328_SKINNY

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Usb hid · IC2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db5d71&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_hid](../../navigation/functional_block/communication/usb_hid/README.md) / [ch9328](../../navigation/functional_block/communication/usb_hid/ch9328/README.md) / [example_0001](../functional_block_communication_usb_hid_ch9328/example/example_0001/README.md)<br>↳ Local bypass · C1 10uF · +5V to GND (inferred, 2.91 mm) | IC2 CH9328_SKINNY (unmatched) |
| [B12 · Local bypass for IC2 (inferred) · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db5d71&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0769](../functional_block_power_supply_bypass/example/example_0769/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-6"></a>
### Strap · SJ1 · SOLDERJUMPER_2WAY

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Strap · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db5d71&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0351](../functional_block_configuration_strap/example/example_0351/README.md) | SJ1 SOLDERJUMPER_2WAY (unmatched) |

<a name="circuit-7"></a>
### Power and data header · JP1 · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Power and data header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db5d71&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1105](../functional_block_connector_header/example/example_1105/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP1 HEADER-1X4ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-8"></a>
### Power and data · JST SH · X1 · 3 pads · 1 mm

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Power and data · JST SH · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db5d71&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [example_0006](../functional_block_connector_uart/example/example_0006/README.md)<br>X1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [jst](../../navigation/functional_block/connector/power_and_data/jst/README.md) / [sh](../../navigation/functional_block/connector/power_and_data/jst/sh/README.md) / [1_mm](../../navigation/functional_block/connector/power_and_data/jst/sh/1_mm/README.md) | [X1 JST SH 3P](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_3_pin_jst_sm03b_srss_tb) |

<a name="circuit-9"></a>
### USB · X6 · USBC

| Circuit and taxonomy | Components |
|---|---|
| [B11 · USB · X6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db5d71&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0153](../functional_block_connector_usb/example/example_0153/README.md) | [X6 USBC](https://oom.lt/electronic_connector_usb_c_surface_mount_16_pin_korean_hroparts_elec_typec31m12) |

<a name="circuit-10"></a>
### VCC rail bypass · C4 · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B13 · VCC rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db5d71&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0680](../functional_block_power_supply_bypass/example/example_0680/README.md) | [C4 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-11"></a>
### 3.3V rail bypass · C2 · 1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B14 · 3.3V rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db5d71&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0752](../functional_block_power_supply_bypass/example/example_0752/README.md) | [C2 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-12"></a>
### +5V rail bypass · C6 · 1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B15 · +5V rail bypass · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db5d71&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0003](../functional_block_power_supply_bypass/example/example_0003/README.md) | [C6 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-13"></a>
### Test contacts · 4 × TESTPOINTROUND1.5MMNO · 2 × TPTP17R

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db5d71&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0353](../functional_block_test_contact/example/example_0353/README.md) | TP1 TESTPOINTROUND1.5MMNO (unmatched) |
| [B17 · Test contacts · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db5d71&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0354](../functional_block_test_contact/example/example_0354/README.md) | TP2 TESTPOINTROUND1.5MMNO (unmatched) |
| [B18 · Test contacts · TP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db5d71&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0355](../functional_block_test_contact/example/example_0355/README.md) | TP3 TESTPOINTROUND1.5MMNO (unmatched) |
| [B19 · Test contacts · TP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db5d71&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0356](../functional_block_test_contact/example/example_0356/README.md) | TP4 TESTPOINTROUND1.5MMNO (unmatched) |
| [B20 · Test contacts · D+0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db5d71&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0310](../functional_block_test_contact/example/example_0310/README.md) | D+0 TPTP17R (unmatched) |
| [B21 · Test contacts · D-0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db5d71&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0311](../functional_block_test_contact/example/example_0311/README.md) | D-0 TPTP17R (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

X1 and JP1 feed IC2 RXD. No TX return is exposed there. SW2 and R5 set GP0 to GP3. SJ1 selects header VCC.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

21 blocks · 88 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
