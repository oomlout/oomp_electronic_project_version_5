# hardware/board/picodvi

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_pico_dvi_picodvi_current/board_explorer.html) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels | Back pin labels |
| :---: | :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) | ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **42 of 51 eligible references (82.4%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 1 other references. The PCB contains 55 footprints. The last render placed 39 component models. Check model coverage for J4, SW2, SW1, SW3, J5, J1, J3, U1, U2, Y1, U3.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3, C7, C11, C22, C23, C24 | 7 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C4, C5, C6, C8, C9, C13 | 7 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C10, C12 | 2 | [`electronic_capacitor_0402_10_pico_farad`](https://oom.lt/electronic_capacitor_0402_10_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1, D2 | 2 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J3, J4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| J6 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R3, R6, R7, R8, R9, R11, R20 | 8 | [`electronic_resistor_0402_2200_ohm`](https://oom.lt/electronic_resistor_0402_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4, R5 | 2 | [`electronic_resistor_0402_27_ohm`](https://oom.lt/electronic_resistor_0402_27_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R10, R12, R13, R14, R15, R16, R17, R18, R19 | 9 | [`electronic_resistor_0402_270_ohm`](https://oom.lt/electronic_resistor_0402_270_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U1 | 1 | [`electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040`](https://oom.lt/electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | USB_OTG | Connector_USB:USB_Micro-B_Molex-105017-0001 | No supported OOMP component family could be inferred. |
| J5 | NOT_HDMI_A | picodvi:HDMI-SS-53000 | No supported OOMP component family could be inferred. |
| REF** | MH_M2 | picodvi:MH_M2 | Component family was inferred, but package size was not. |
| SW1 | SW_Push | picodvi:SW_SPST_PTS815 | No supported OOMP component family could be inferred. |
| SW2 | SW_Push | picodvi:SW_SPST_PTS815 | No supported OOMP component family could be inferred. |
| SW3 | SW_Push | picodvi:SW_SPST_PTS815 | No supported OOMP component family could be inferred. |
| U2 | NCP115ASN330 | Package_TO_SOT_SMD:SOT-23-5_HandSoldering | No supported OOMP component family could be inferred. |
| U3 | W25Q16JV | Package_SON:WSON-8-1EP_6x5mm_P1.27mm_EP3.4x4mm | No supported OOMP component family could be inferred. |
| Y1 | 12 M | Crystal:Crystal_SMD_3225-4Pin_3.2x2.5mm | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/PicoDVI)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_pico_dvi_picodvi_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [unclassified](../../navigation/board_pattern/unclassified/README.md) / [pcb_only](../../navigation/board_pattern/unclassified/pcb_only/README.md) / [example_0004](../board_pattern_unclassified_pcb_only/example/example_0004/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="picodvi modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0058/README.md) · [UART](../interface_digital_uart/example/example_0026/README.md) · [USB data](../interface_digital_usb/example/example_0018/README.md) · [SWD](../interface_programming_swd/example/example_0008/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0028/README.md) · [USB receptacle](../component_role_connector_usb_receptacle/example/example_0013/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0036/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0043/README.md) |

**Still to verify** · Obtain the matching schematic for the recorded upstream design and compare every terminal group.

[Capacitor](#circuit-1) | [+3V3 rail bypass](#circuit-2) | [VBUS rail bypass](#circuit-3) | [Status](#circuit-4) | [USB](#circuit-5) | [SWD header](#circuit-6) | [GPIO header](#circuit-7) | [Contact](#circuit-8) | [Power header](#circuit-9) | [Rail bias](#circuit-10) | [Resistor](#circuit-11) | [I2c pullup](#circuit-12) | [Switch](#circuit-13) | [Microcontroller](#circuit-14) | [Device](#circuit-15) | [Flash](#circuit-16) | [Crystal](#circuit-17)

<a name="circuit-1"></a>
### Capacitor · 2 × 10p

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Capacitor · C10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0022](../functional_block_analog_capacitor/example/example_0022/README.md) | [C10 10p](https://oom.lt/electronic_capacitor_0402_10_pico_farad) |
| [B3 · Capacitor · C12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0023](../functional_block_analog_capacitor/example/example_0023/README.md) | [C12 10p](https://oom.lt/electronic_capacitor_0402_10_pico_farad) |

<a name="circuit-2"></a>
### +3V3 rail bypass · 3 × 1u

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · +3V3 rail bypass · C11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0044](../functional_block_power_supply_bypass/example/example_0044/README.md) | [C11 1u](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B4 · +3V3 rail bypass · C22](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0045](../functional_block_power_supply_bypass/example/example_0045/README.md) | [C22 1u](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B5 · +3V3 rail bypass · C23](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0046](../functional_block_power_supply_bypass/example/example_0046/README.md) | [C23 1u](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |

<a name="circuit-3"></a>
### VBUS rail bypass · 2 × 1u

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · VBUS rail bypass · C24](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0047](../functional_block_power_supply_bypass/example/example_0047/README.md) | [C24 1u](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B7 · VBUS rail bypass · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0048](../functional_block_power_supply_bypass/example/example_0048/README.md) | [C7 1u](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |

<a name="circuit-4"></a>
### Status · 2 × LED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Status · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0105](../functional_block_indicator_status/example/example_0105/README.md) | [D1 LED](https://oom.lt/electronic_led_0805) · [R6 2k2](https://oom.lt/electronic_resistor_0402_2200_ohm) |
| [B9 · Status · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0106](../functional_block_indicator_status/example/example_0106/README.md) | [D2 LED](https://oom.lt/electronic_led_0805) · [R11 2k2](https://oom.lt/electronic_resistor_0402_2200_ohm) |

<a name="circuit-5"></a>
### USB · J1 · USB_OTG

| Circuit and taxonomy | Components |
|---|---|
| [B10 · USB · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0008](../functional_block_connector_usb/example/example_0008/README.md) | J1 USB_OTG (unmatched) |

<a name="circuit-6"></a>
### SWD header · J2 · 5 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B11 · SWD header · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0064](../functional_block_connector_header/example/example_0064/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [swd](../../navigation/functional_block/connector/swd/README.md) / [header](../../navigation/functional_block/connector/swd/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/swd/header/2_54_mm/README.md) | [J2 Conn_01x05](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |

<a name="circuit-7"></a>
### GPIO header · 2 × 2 × 6 · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B12 · GPIO header · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0065](../functional_block_connector_header/example/example_0065/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/gpio/header/2_54_mm/dual_row/README.md) | [J3 02x06](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_12_pin) |
| [B13 · GPIO header · J4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0066](../functional_block_connector_header/example/example_0066/README.md)<br>J4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/gpio/header/2_54_mm/dual_row/README.md) | [J4 02x06](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_12_pin) |

<a name="circuit-8"></a>
### Contact · J5 · NOT_HDMI_A

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Contact · J5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0002](../functional_block_connector_contact/example/example_0002/README.md) | J5 NOT_HDMI_A (unmatched) |

<a name="circuit-9"></a>
### Power header · J6 · 2 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Power header · J6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0067](../functional_block_connector_header/example/example_0067/README.md)<br>J6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [J6 Conn_01x02](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-10"></a>
### Rail bias · 2 × 2k2 · 

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Rail bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0028](../functional_block_analog_rail_bias/example/example_0028/README.md) | [R1 2k2](https://oom.lt/electronic_resistor_0402_2200_ohm) |
| [B26 · Rail bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0029](../functional_block_analog_rail_bias/example/example_0029/README.md) | R2  (unmatched) |
| [B31 · Rail bias · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0030](../functional_block_analog_rail_bias/example/example_0030/README.md) | [R7 2k2](https://oom.lt/electronic_resistor_0402_2200_ohm) |

<a name="circuit-11"></a>
### Resistor · 9 × 270 · 2 × 2k2 + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Resistor · R10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0054](../functional_block_analog_resistor/example/example_0054/README.md) | [R10 270](https://oom.lt/electronic_resistor_0402_270_ohm) |
| [B18 · Resistor · R12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0055](../functional_block_analog_resistor/example/example_0055/README.md) | [R12 270](https://oom.lt/electronic_resistor_0402_270_ohm) |
| [B19 · Resistor · R13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0056](../functional_block_analog_resistor/example/example_0056/README.md) | [R13 270](https://oom.lt/electronic_resistor_0402_270_ohm) |
| [B20 · Resistor · R14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0057](../functional_block_analog_resistor/example/example_0057/README.md) | [R14 270](https://oom.lt/electronic_resistor_0402_270_ohm) |
| [B21 · Resistor · R15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0058](../functional_block_analog_resistor/example/example_0058/README.md) | [R15 270](https://oom.lt/electronic_resistor_0402_270_ohm) |
| [B22 · Resistor · R16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0059](../functional_block_analog_resistor/example/example_0059/README.md) | [R16 270](https://oom.lt/electronic_resistor_0402_270_ohm) |
| [B23 · Resistor · R17](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0060](../functional_block_analog_resistor/example/example_0060/README.md) | [R17 270](https://oom.lt/electronic_resistor_0402_270_ohm) |
| [B24 · Resistor · R18](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0061](../functional_block_analog_resistor/example/example_0061/README.md) | [R18 270](https://oom.lt/electronic_resistor_0402_270_ohm) |
| [B25 · Resistor · R19](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0062](../functional_block_analog_resistor/example/example_0062/README.md) | [R19 270](https://oom.lt/electronic_resistor_0402_270_ohm) |
| [B27 · Resistor · R20](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0063](../functional_block_analog_resistor/example/example_0063/README.md) | [R20 2k2](https://oom.lt/electronic_resistor_0402_2200_ohm) |
| [B28 · Resistor · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0064](../functional_block_analog_resistor/example/example_0064/README.md) | [R3 2k2](https://oom.lt/electronic_resistor_0402_2200_ohm) |
| [B29 · Resistor · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0065](../functional_block_analog_resistor/example/example_0065/README.md) | [R4 27R](https://oom.lt/electronic_resistor_0402_27_ohm) |
| [B30 · Resistor · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0066](../functional_block_analog_resistor/example/example_0066/README.md) | [R5 27R](https://oom.lt/electronic_resistor_0402_27_ohm) |

<a name="circuit-12"></a>
### I2c pullup · 2 × 2k2

| Circuit and taxonomy | Components |
|---|---|
| [B32 · I2c pullup · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c_pullup](../../navigation/functional_block/communication/i2c_pullup/README.md) / [example_0003](../functional_block_communication_i2c_pullup/example/example_0003/README.md) | [R8 2k2](https://oom.lt/electronic_resistor_0402_2200_ohm) |
| [B33 · I2c pullup · R9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c_pullup](../../navigation/functional_block/communication/i2c_pullup/README.md) / [example_0004](../functional_block_communication_i2c_pullup/example/example_0004/README.md) | [R9 2k2](https://oom.lt/electronic_resistor_0402_2200_ohm) |

<a name="circuit-13"></a>
### Switch · 3 × SW_Push

| Circuit and taxonomy | Components |
|---|---|
| [B34 · Switch · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0037](../functional_block_input_switch/example/example_0037/README.md) | SW1 SW_Push (unmatched) |
| [B35 · Switch · SW2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0038](../functional_block_input_switch/example/example_0038/README.md) | SW2 SW_Push (unmatched) |
| [B36 · Switch · SW3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0039](../functional_block_input_switch/example/example_0039/README.md) | SW3 SW_Push (unmatched) |

<a name="circuit-14"></a>
### Microcontroller · U1 · RP2040

| Circuit and taxonomy | Components |
|---|---|
| [B37 · Microcontroller · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [example_0001](../functional_block_controller_microcontroller/example/example_0001/README.md) | [U1 RP2040](https://oom.lt/electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040) · [C1 1u](https://oom.lt/electronic_capacitor_0402_1_micro_farad) · [C2 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C3 1u](https://oom.lt/electronic_capacitor_0402_1_micro_farad) · [C4 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C5 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C6 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C8 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C9 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-15"></a>
### Device · U2 · NCP115ASN330

| Circuit and taxonomy | Components |
|---|---|
| [B38 · Device · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [unresolved](../../navigation/functional_block/unresolved/README.md) / [device](../../navigation/functional_block/unresolved/device/README.md) / [example_0008](../functional_block_unresolved_device/example/example_0008/README.md) | U2 NCP115ASN330 (unmatched) |

<a name="circuit-16"></a>
### Flash · U3 · W25Q16JV

| Circuit and taxonomy | Components |
|---|---|
| [B39 · Flash · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [flash](../../navigation/functional_block/memory/flash/README.md) / [example_0001](../functional_block_memory_flash/example/example_0001/README.md) | U3 W25Q16JV (unmatched) · [C13 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-17"></a>
### Crystal · Y1 · 12 M

| Circuit and taxonomy | Components |
|---|---|
| [B40 · Crystal · Y1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0006](../functional_block_clock_crystal/example/example_0006/README.md) | Y1 12 M (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

/DVI_CK+ and /DVI_D0+ occur alongside flash nets. Preserve J5 value NOT_HDMI_A without inferring interface compliance.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

40 blocks · 217 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Obtain the matching schematic for the recorded upstream design and compare every terminal group.
<!-- catalogue-blocks:end -->
