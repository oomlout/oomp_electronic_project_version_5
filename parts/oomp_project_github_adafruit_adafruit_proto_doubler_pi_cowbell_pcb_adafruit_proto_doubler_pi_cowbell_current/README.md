# Adafruit Proto Doubler PiCowbell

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

OOMP matched **21 of 25 eligible references (84.0%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 87 other references. The PCB contains 80 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| CONN1 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| ENA_SW0 | 1 | [`electronic_switch_slide_surface_mount_spdt_alps_alpine_ssss811101`](https://oom.lt/electronic_switch_slide_surface_mount_spdt_alps_alpine_ssss811101) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| JP1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_20_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP5, JP6 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_19_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_19_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1 | 1 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED2 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q3 | 1 | [`electronic_transistor_x2_dfn2015_3_mosfet_p_channel_enhancement_mode_16_volt_diodes_incorporated_dmg3415ufy4q_7`](https://oom.lt/electronic_transistor_x2_dfn2015_3_mosfet_p_channel_enhancement_mode_16_volt_diodes_incorporated_dmg3415ufy4q_7) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| R1, R3, R4 | 3 | [`electronic_resistor_0402_4700_ohm`](https://oom.lt/electronic_resistor_0402_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R5 | 2 | [`electronic_resistor_0402_22000_ohm`](https://oom.lt/electronic_resistor_0402_22000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U1 | 1 | [`electronic_ic_power_management_battery_charger_ic_sot_23_5_microchip_mcp73831t_2aci_ot`](https://oom.lt/electronic_ic_power_management_battery_charger_ic_sot_23_5_microchip_mcp73831t_2aci_ot) | Catalogue order code or supplier number, footprint and pad count agree. | awaiting render |
| U$5, U$7, U$15, U$16 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CB1 | PICOWBELL_DUALSMTTHM | PICOWBELL_DUALSMTTHM | Component family was inferred, but package size was not. |
| CB2 | PICOWBELL_DUALSMTTHM | PICOWBELL_DUALSMTTHM | Component family was inferred, but package size was not. |
| SW1 | RA Tact | SPST_TACTILE_RA | No supported OOMP component family could be inferred. |
| X3 | JST_2PH | JSTPH2_BATT | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Proto-Doubler-PiCowbell-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95be97) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_proto_doubler_pi_cowbell_pcb_adafruit_proto_doubler_pi_cowbell_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [adapter](../../navigation/board_pattern/adapter/README.md) / [carrier](../../navigation/board_pattern/adapter/carrier/README.md) / [example_0012](../board_pattern_adapter_carrier/example/example_0012/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit Proto Doubler Pi Cowbell modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0484/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0542/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0543/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0191/README.md) |

**Still to verify** · Reconstruct PR1 through PR23, each with two wires and three vias but no schematic contacts. Three additional single vias are separate.

[Charger](#circuit-1) | [Charge program](#circuit-2) | [Load switch](#circuit-3) | [Charge status](#circuit-4) | [Enable](#circuit-5) | [Power · JST PH](#circuit-6) | [GPIO header](#circuit-7) | [I²C · JST SH](#circuit-8) | [Picowbell](#circuit-9) | [VBAT rail bypass](#circuit-10) | [Rail isolation](#circuit-11) | [Reset](#circuit-12)

<a name="circuit-1"></a>
### Charger · U1 · MCP73831T-2ACI/OT

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Charger · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95be97&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [mcp73831](../../navigation/functional_block/battery/charger/mcp73831/README.md) / [example_0019](../functional_block_battery_charger_mcp73831/example/example_0019/README.md)<br>↳ Local bypass · C1 10uF · VBUS to GND | [U1 MCP73831T-2ACI/OT](https://oom.lt/electronic_ic_power_management_battery_charger_ic_sot_23_5_microchip_mcp73831t_2aci_ot) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-2"></a>
### Charge program · R3 · 4.7K

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Charge program · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95be97&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charge_program](../../navigation/functional_block/battery/charge_program/README.md) / [example_0010](../functional_block_battery_charge_program/example/example_0010/README.md) | [R3 4.7K](https://oom.lt/electronic_resistor_0402_4700_ohm) · [R4 4.7K](https://oom.lt/electronic_resistor_0402_4700_ohm) · SJ1 SOLDERJUMPERCLOSED (unmatched) |

<a name="circuit-3"></a>
### Load switch · Q3 · DMG3415UFY

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Load switch · Q3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95be97&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [load_switch](../../navigation/functional_block/power_supply/load_switch/README.md) / [example_0010](../functional_block_power_supply_load_switch/example/example_0010/README.md) | [Q3 DMG3415UFY](https://oom.lt/electronic_transistor_x2_dfn2015_3_mosfet_p_channel_enhancement_mode_16_volt_diodes_incorporated_dmg3415ufy4q_7) · [R5 22K](https://oom.lt/electronic_resistor_0402_22000_ohm) |

<a name="circuit-4"></a>
### Charge status · LED1 · ORANGE

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Charge status · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95be97&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [charge](../../navigation/functional_block/indicator/status/charge/README.md) / [example_0007](../functional_block_indicator_status_charge/example/example_0007/README.md) | [LED1 ORANGE](https://oom.lt/electronic_led_0603) · [R1 4.7K](https://oom.lt/electronic_resistor_0402_4700_ohm) · [LED2 GREEN](https://oom.lt/electronic_led_0603_green) · [R2 22K](https://oom.lt/electronic_resistor_0402_22000_ohm) |

<a name="circuit-5"></a>
### Enable · ENA_SW0 · SPDT_RA

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Enable · ENA_SW0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95be97&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [enable](../../navigation/functional_block/configuration/enable/README.md) / [example_0002](../functional_block_configuration_enable/example/example_0002/README.md) | [ENA_SW0 SPDT_RA](https://oom.lt/electronic_switch_slide_surface_mount_spdt_alps_alpine_ssss811101) |

<a name="circuit-6"></a>
### Power · JST PH · X3 · 2 pads · 2 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Power · JST PH · X3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95be97&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [example_0020](../functional_block_connector_battery/example/example_0020/README.md)<br>X3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [jst](../../navigation/functional_block/connector/power/jst/README.md) / [ph](../../navigation/functional_block/connector/power/jst/ph/README.md) / [2_mm](../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | X3 JST_2PH (unmatched) |

<a name="circuit-7"></a>
### GPIO header · 2 × 19 pads · 2.54 mm · 2 × 20 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B7 · GPIO header · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95be97&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0728](../functional_block_connector_header/example/example_0728/README.md)<br>JP5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP5 HEADER-1X19](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_19_pin) |
| [B8 · GPIO header · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95be97&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0730](../functional_block_connector_header/example/example_0730/README.md)<br>JP6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP6 HEADER-1X19](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_19_pin) |
| [B9 · GPIO header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95be97&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0731](../functional_block_connector_header/example/example_0731/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP1 HEADER-1X20_70MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) |
| [B10 · GPIO header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95be97&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0729](../functional_block_connector_header/example/example_0729/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP2 HEADER-1X20_70MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) |

<a name="circuit-8"></a>
### I²C · JST SH · CONN1 · 4 pads · 1 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B11 · I²C · JST SH · CONN1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95be97&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [stemma_qt](../../navigation/functional_block/connector/i2c/stemma_qt/README.md) / [example_0118](../functional_block_connector_i2c_stemma_qt/example/example_0118/README.md)<br>CONN1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [sh](../../navigation/functional_block/connector/i2c/jst/sh/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | [CONN1 STEMMA_I2C_QT](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) |

<a name="circuit-9"></a>
### Picowbell · 2 × PICOWBELL_DUALSMTTHM

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Picowbell · CB1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95be97&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [picowbell](../../navigation/functional_block/connector/picowbell/README.md) / [example_0003](../functional_block_connector_picowbell/example/example_0003/README.md) | CB1 PICOWBELL_DUALSMTTHM (unmatched) |
| [B13 · Picowbell · CB2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95be97&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [picowbell](../../navigation/functional_block/connector/picowbell/README.md) / [example_0004](../functional_block_connector_picowbell/example/example_0004/README.md) | CB2 PICOWBELL_DUALSMTTHM (unmatched) |

<a name="circuit-10"></a>
### VBAT rail bypass · C2 · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B14 · VBAT rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95be97&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0543](../functional_block_power_supply_bypass/example/example_0543/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-11"></a>
### Rail isolation · SJ2 · SOLDERJUMPERCLOSED

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Rail isolation · SJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95be97&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [rail_isolation](../../navigation/functional_block/power_supply/rail_isolation/README.md) / [example_0003](../functional_block_power_supply_rail_isolation/example/example_0003/README.md) | SJ2 SOLDERJUMPERCLOSED (unmatched) |

<a name="circuit-12"></a>
### Reset · SW1 · RA Tact

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Reset · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95be97&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0055](../functional_block_programming_reset/example/example_0055/README.md) | SW1 RA Tact (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

X3.2 is VBAT. SJ2 separates U1 VBAT from X3. Q3 drain is VBAT, source VSYS and gate VBUS. SW1 and ENA_SW0 have separate functions.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

16 blocks · 445 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Reconstruct PR1 through PR23, each with two wires and three vias but no schematic contacts. Three additional single vias are separate.

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `3.3V` | supply | 11 | B12, B13, B11, B10, B8 | 62.23 |
| `GND` | return | 95 | B1, B14, B12, B13, B11, B5, B9, B10, B7, B8, B4, B2, B3, B16, B6 | 374.02 |
| `Net-(U1-PROG)` | control | 3 | B2, B1 | 2.64 |
| `Net-(U1-STAT)` | control | 3 | B4, B1 | 2.38 |
| `Net-(U1-VBAT)` | supply | 2 | B15, B1 | 2.84 |
| `VBAT` | supply | 4 | B14, B3, B15, B6 | 11.34 |
| `VBUS` | supply | 14 | B1, B12, B13, B10, B4, B3 | 65.15 |
| `VREF` | reference_or_sense | 10 | B12, B13, B10, B8 | 40.24 |
| `VSYS` | supply | 11 | B12, B13, B10, B8, B3 | 49.14 |
| `~{EN}` | control | 11 | B12, B13, B5, B10, B8 | 87.34 |

Copper groups without assigned contact pairs are listed separately in the analysis.

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->
