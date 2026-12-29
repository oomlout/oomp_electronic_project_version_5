# Adafruit Proto Tripler PiCowbell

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

OOMP matched **24 of 31 eligible references (77.4%)**. Those matches cover 13 distinct catalogue entries. The matcher excluded 103 other references. The PCB contains 89 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| CONN1 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| ENA_SW0 | 1 | [`electronic_switch_slide_surface_mount_spdt_alps_alpine_ssss811101`](https://oom.lt/electronic_switch_slide_surface_mount_spdt_alps_alpine_ssss811101) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| JP1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_20_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP5, JP6 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_19_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_19_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP7, JP8 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_18_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_18_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1 | 1 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED2 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q3 | 1 | [`electronic_transistor_x2_dfn2015_3_mosfet_p_channel_enhancement_mode_16_volt_diodes_incorporated_dmg3415ufy4q_7`](https://oom.lt/electronic_transistor_x2_dfn2015_3_mosfet_p_channel_enhancement_mode_16_volt_diodes_incorporated_dmg3415ufy4q_7) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| R1, R3, R4 | 3 | [`electronic_resistor_0402_4700_ohm`](https://oom.lt/electronic_resistor_0402_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R5, R6 | 3 | [`electronic_resistor_0402_22000_ohm`](https://oom.lt/electronic_resistor_0402_22000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U1 | 1 | [`electronic_ic_power_management_battery_charger_ic_sot_23_5_microchip_mcp73831t_2aci_ot`](https://oom.lt/electronic_ic_power_management_battery_charger_ic_sot_23_5_microchip_mcp73831t_2aci_ot) | Catalogue order code or supplier number, footprint and pad count agree. | awaiting render |
| U$5, U$7, U$15, U$16 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CB1 | PICOWBELL_DUALSMTTHM | PICOWBELL_DUALSMTTHM | Component family was inferred, but package size was not. |
| CB2 | PICOWBELL_DUALSMTTHM | PICOWBELL_DUALSMTTHM | Component family was inferred, but package size was not. |
| CB3 | PICOWBELL_DUALSMTTHM | PICOWBELL_DUALSMTTHM | Component family was inferred, but package size was not. |
| LED3 | WS2812B_3535FULL | LED3535_FULLPADS | Component family was inferred, but package size was not. |
| SW1 | RA Tact | SPST_TACTILE_RA | No supported OOMP component family could be inferred. |
| X1 | EYE_SPI_DISPLAY_SLIM | EYE_SPI_DISPLAY_SLIM | No supported OOMP component family could be inferred. |
| X3 | JST_2PH | JSTPH2_BATT | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Proto-Tripler-PiCowbell-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14819a) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_proto_tripler_pi_cowbell_pcb_adafruit_proto_tripler_pi_cowbell_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [adapter](../../navigation/board_pattern/adapter/README.md) / [example_0009](../board_pattern_adapter/example/example_0009/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit Proto Tripler Pi Cowbell modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0063/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0074/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0076/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0023/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Charger](#circuit-1) | [Activity](#circuit-2) | [Rail bias](#circuit-3) | [Resistor](#circuit-4) | [Transistor](#circuit-5) | [Strap](#circuit-6) | [Power · JST PH](#circuit-7) | [Fpc](#circuit-8) | [GPIO header](#circuit-9) | [GPIO header](#circuit-10) | [I²C · JST SH](#circuit-11) | [Switch](#circuit-12) | [Addressable LED](#circuit-13) | [VBAT rail bypass](#circuit-14)

<a name="circuit-1"></a>
### Charger · U1 · MCP73831T-2ACI/OT

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Charger · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14819a&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [example_0004](../functional_block_battery_charger/example/example_0004/README.md)<br>↳ Local bypass · C1 10uF · VBUS to GND (inferred, 1.92 mm) | [U1 MCP73831T-2ACI/OT](https://oom.lt/electronic_ic_power_management_battery_charger_ic_sot_23_5_microchip_mcp73831t_2aci_ot) · [R3 4.7K](https://oom.lt/electronic_resistor_0402_4700_ohm) |
| [B26 · Local bypass for U1 (inferred) · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14819a&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0239](../functional_block_power_supply_bypass/example/example_0239/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-2"></a>
### Activity · GREEN · ORANGE

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Activity · LED2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14819a&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0027](../functional_block_indicator_activity/example/example_0027/README.md) | [LED2 GREEN](https://oom.lt/electronic_led_0603_green) · [R2 22K](https://oom.lt/electronic_resistor_0402_22000_ohm) |
| [B3 · Activity · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14819a&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0028](../functional_block_indicator_activity/example/example_0028/README.md) | [LED1 ORANGE](https://oom.lt/electronic_led_0603) · [R1 4.7K](https://oom.lt/electronic_resistor_0402_4700_ohm) |

<a name="circuit-3"></a>
### Rail bias · 2 × 22K

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Rail bias · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14819a&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0052](../functional_block_analog_rail_bias/example/example_0052/README.md) | [R5 22K](https://oom.lt/electronic_resistor_0402_22000_ohm) |
| [B5 · Rail bias · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14819a&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0053](../functional_block_analog_rail_bias/example/example_0053/README.md) | [R6 22K](https://oom.lt/electronic_resistor_0402_22000_ohm) |

<a name="circuit-4"></a>
### Resistor · R4 · 4.7K

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Resistor · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14819a&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0074](../functional_block_analog_resistor/example/example_0074/README.md) | [R4 4.7K](https://oom.lt/electronic_resistor_0402_4700_ohm) |

<a name="circuit-5"></a>
### Transistor · Q3 · DMG3415UFY

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Transistor · Q3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14819a&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [example_0005](../functional_block_analog_transistor/example/example_0005/README.md) | [Q3 DMG3415UFY](https://oom.lt/electronic_transistor_x2_dfn2015_3_mosfet_p_channel_enhancement_mode_16_volt_diodes_incorporated_dmg3415ufy4q_7) |

<a name="circuit-6"></a>
### Strap · 3 × SOLDERJUMPERCLOSED

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Strap · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14819a&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0030](../functional_block_configuration_strap/example/example_0030/README.md) | SJ1 SOLDERJUMPERCLOSED (unmatched) |
| [B9 · Strap · SJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14819a&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0032](../functional_block_configuration_strap/example/example_0032/README.md) | SJ2 SOLDERJUMPERCLOSED (unmatched) |
| [B10 · Strap · SJ3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14819a&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0031](../functional_block_configuration_strap/example/example_0031/README.md) | SJ3 SOLDERJUMPERCLOSED (unmatched) |

<a name="circuit-7"></a>
### Power · JST PH · X3 · 2 pads · 2 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Power · JST PH · X3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14819a&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0008](../functional_block_connector_contact/example/example_0008/README.md)<br>X3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [jst](../../navigation/functional_block/connector/power/jst/README.md) / [ph](../../navigation/functional_block/connector/power/jst/ph/README.md) / [2_mm](../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | X3 JST_2PH (unmatched) |

<a name="circuit-8"></a>
### Fpc · X1 · EYE_SPI_DISPLAY_SLIM

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Fpc · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14819a&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [fpc](../../navigation/functional_block/connector/fpc/README.md) / [example_0003](../functional_block_connector_fpc/example/example_0003/README.md) | X1 EYE_SPI_DISPLAY_SLIM (unmatched) |

<a name="circuit-9"></a>
### GPIO header · 2 × 18 pads · 2.54 mm · 2 × 19 pads · 2.54 mm + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B13 · GPIO header · JP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14819a&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0112](../functional_block_connector_header/example/example_0112/README.md)<br>JP7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP7 HEADER-1X18](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_18_pin) |
| [B14 · GPIO header · JP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14819a&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0113](../functional_block_connector_header/example/example_0113/README.md)<br>JP8 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP8 HEADER-1X18](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_18_pin) |
| [B15 · GPIO header · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14819a&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0114](../functional_block_connector_header/example/example_0114/README.md)<br>JP5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP5 HEADER-1X19](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_19_pin) |
| [B16 · GPIO header · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14819a&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0115](../functional_block_connector_header/example/example_0115/README.md)<br>JP6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP6 HEADER-1X19](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_19_pin) |
| [B17 · GPIO header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14819a&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0175](../functional_block_connector_header/example/example_0175/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP1 HEADER-1X20_70MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) |
| [B18 · GPIO header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14819a&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0176](../functional_block_connector_header/example/example_0176/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP2 HEADER-1X20_70MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) |

<a name="circuit-10"></a>
### GPIO header · 3 × 160 pads

| Circuit and taxonomy | Components |
|---|---|
| [B19 · GPIO header · CB1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14819a&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [picowbell](../../navigation/functional_block/connector/header/picowbell/README.md) / [example_0001](../functional_block_connector_header_picowbell/example/example_0001/README.md)<br>CB1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) | CB1 PICOWBELL_DUALSMTTHM (unmatched) |
| [B20 · GPIO header · CB2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14819a&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [picowbell](../../navigation/functional_block/connector/header/picowbell/README.md) / [example_0001](../functional_block_connector_header_picowbell/example/example_0001/README.md)<br>CB2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) | CB2 PICOWBELL_DUALSMTTHM (unmatched) |
| [B21 · GPIO header · CB3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14819a&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [picowbell](../../navigation/functional_block/connector/header/picowbell/README.md) / [example_0001](../functional_block_connector_header_picowbell/example/example_0001/README.md)<br>CB3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) | CB3 PICOWBELL_DUALSMTTHM (unmatched) |

<a name="circuit-11"></a>
### I²C · JST SH · CONN1 · 4 pads · 1 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B22 · I²C · JST SH · CONN1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14819a&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [stemma_qt](../../navigation/functional_block/connector/i2c/stemma_qt/README.md) / [example_0033](../functional_block_connector_i2c_stemma_qt/example/example_0033/README.md)<br>CONN1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [sh](../../navigation/functional_block/connector/i2c/jst/sh/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | [CONN1 STEMMA_I2C_QT](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) |

<a name="circuit-12"></a>
### Switch · RA Tact · SPDT_RA

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Switch · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14819a&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0048](../functional_block_input_switch/example/example_0048/README.md) | SW1 RA Tact (unmatched) |
| [B24 · Switch · ENA_SW0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14819a&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0049](../functional_block_input_switch/example/example_0049/README.md) | [ENA_SW0 SPDT_RA](https://oom.lt/electronic_switch_slide_surface_mount_spdt_alps_alpine_ssss811101) |

<a name="circuit-13"></a>
### Addressable LED · LED3 · WS2812B_3535FULL

| Circuit and taxonomy | Components |
|---|---|
| [B25 · Addressable LED · LED3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14819a&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [addressable_led](../../navigation/functional_block/lighting/addressable_led/README.md) / [ws2812](../../navigation/functional_block/lighting/addressable_led/ws2812/README.md) / [example_0002](../functional_block_lighting_addressable_led_ws2812/example/example_0002/README.md) | LED3 WS2812B_3535FULL (unmatched) |

<a name="circuit-14"></a>
### VBAT rail bypass · C2 · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B27 · VBAT rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14819a&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0240](../functional_block_power_supply_bypass/example/example_0240/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

CB1 through CB3 share Pico signals. The shorter rows omit different end contacts. U1 and Q3 provide battery support.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

27 blocks · 669 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP7](oomp_normalized/presentation/functional_blocks.html#B13) | Pico ADC and GPIO | IO18 to IO22 with VBUS. AD0 to AD2, VREF and VSYS share the host contacts. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B14) | Pico GPIO | IO0 to IO13 and common ground parallel the Pico contacts. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B15) | Pico GPIO | IO1 to IO15 and common ground parallel the Pico contacts. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B16) | Pico ADC and GPIO | IO16 to IO22 without VBUS. AD0 to AD2, VREF and VSYS share the host contacts. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B17) | Pico GPIO | IO0 to IO15 and common ground parallel the Pico contacts. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B18) | Pico ADC and GPIO | IO16 to IO22 with VBUS. AD0 to AD2, VREF and VSYS share the host contacts. |
| [CB1](oomp_normalized/presentation/functional_blocks.html#B19) | Pico expansion | IO0 to IO22 and AD0 to AD2 share three host sites. Check VBUS, VSYS, reset and enable. |
| [CB2](oomp_normalized/presentation/functional_blocks.html#B20) | Pico expansion | IO0 to IO22 and AD0 to AD2 share three host sites. Check VBUS, VSYS, reset and enable. |
| [CB3](oomp_normalized/presentation/functional_blocks.html#B21) | Pico expansion | IO0 to IO22 and AD0 to AD2 share three host sites. Check VBUS, VSYS, reset and enable. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED3](oomp_normalized/presentation/functional_blocks.html#B25)

Input side · R6.2 (22K, other side C1.2, C2.2, CB1.S15, CB1.S16, CB1.S25, CB1.S26, CB1.S35, CB1.S36, CB1.S45, CB1.S46, CB1.S5, CB1.S55, CB1.S56, CB1.S6, CB1.S65, CB1.S66, CB1.S75, CB1.S76, CB1.T15, CB1.T16, CB1.T25, CB1.T26, CB1.T35, CB1.T36, CB1.T45, CB1.T46, CB1.T5, CB1.T55, CB1.T56, CB1.T6, CB1.T65, CB1.T66, CB1.T75, CB1.T76, CB2.S15, CB2.S16, CB2.S25, CB2.S26, CB2.S35, CB2.S36, CB2.S45, CB2.S46, CB2.S5, CB2.S55, CB2.S56, CB2.S6, CB2.S65, CB2.S66, CB2.S75, CB2.S76, CB2.T15, CB2.T16, CB2.T25, CB2.T26, CB2.T35, CB2.T36, CB2.T45, CB2.T46, CB2.T5, CB2.T55, CB2.T56, CB2.T6, CB2.T65, CB2.T66, CB2.T75, CB2.T76, CB3.S15, CB3.S16, CB3.S25, CB3.S26, CB3.S35, CB3.S36, CB3.S45, CB3.S46, CB3.S5, CB3.S55, CB3.S56, CB3.S6, CB3.S65, CB3.S66, CB3.S75, CB3.S76, CB3.T15, CB3.T16, CB3.T25, CB3.T26, CB3.T35, CB3.T36, CB3.T45, CB3.T46, CB3.T5, CB3.T55, CB3.T56, CB3.T6, CB3.T65, CB3.T66, CB3.T75, CB3.T76, CONN1.1, ENA_SW0.A, JP1.13, JP1.18, JP1.3, JP1.8, JP2.13, JP2.18, JP2.3, JP2.8, JP5.13, JP5.18, JP5.3, JP5.8, JP6.12, JP6.17, JP6.2, JP6.7, JP7.13, JP7.18, JP7.3, JP7.8, JP8.1, JP8.11, JP8.16, JP8.6, LED2.C, LED3.4, R3.2, R5.1, SJ1.2, SW1.2, SW1.MT1, SW1.MT2, U1.2, X1.3, X1.SUPPORT1, X1.SUPPORT2, X3.1, X3.NC1, X3.NC2), SJ3.2

Output side · no further contact on this net
<!-- catalogue-blocks:end -->
