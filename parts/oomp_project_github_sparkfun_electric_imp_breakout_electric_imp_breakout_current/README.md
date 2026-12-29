# hardware/electric-imp-breakout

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

OOMP matched **10 of 16 eligible references (62.5%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 26 other references. The PCB contains 24 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_1210_10_micro_farad`](https://oom.lt/electronic_capacitor_1210_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0805_22_micro_farad`](https://oom.lt/electronic_capacitor_0805_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_9_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q1 | 1 | [`electronic_transistor_sot_23_mosfet_p_channel_enhancement_mode_30_volt_diodes_incorporated_dmg2307l_7`](https://oom.lt/electronic_transistor_sot_23_mosfet_p_channel_enhancement_mode_30_volt_diodes_incorporated_dmg2307l_7) | Catalogue order code or supplier number, footprint and pad count agree. | awaiting render |
| R1, R3 | 2 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U2 | 1 | [`electronic_ic_power_management_buck_converter_3_3_volt_wson_8_texas_instruments_tps62172dsgr`](https://oom.lt/electronic_ic_power_management_buck_converter_3_3_volt_wson_8_texas_instruments_tps62172dsgr) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| JP3 | M02SMD | 1X02_SMD | PCB pad count or mounting type conflicts with the inferred part. |
| JP4 | M02-JST-2-PTH-NO_SILK | JST-2-PTH-NS | No supported OOMP component family could be inferred. |
| L1 | 2.2uH | VLF4012A | Component family was inferred, but package size was not. |
| U3 | ATSHA204-TSU | SOT23-3 | No supported OOMP component family could be inferred. |
| U4 | ELECTRIC_IMP | SD_1_1 | No supported OOMP component family could be inferred. |
| X1 | USBSMD | USB-MINIB | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Electric_Imp_Breakout)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=424502) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_electric_imp_breakout_electric_imp_breakout_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [example_0015](../board_pattern_interface/example/example_0015/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="electric imp breakout modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0160/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0244/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0215/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Switching converter](#circuit-1) | [Source selection](#circuit-2) | [Secure element](#circuit-3) | [Rail bias](#circuit-4) | [Power · JST](#circuit-5) | [Battery](#circuit-6) | [Electric imp](#circuit-7) | [Power header](#circuit-8) | [GPIO header](#circuit-9) | [USB](#circuit-10)

<a name="circuit-1"></a>
### Switching converter · U2 · TPS62172

A switching converter changes the supply voltage.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Switching converter · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=424502&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [buck](../../navigation/functional_block/power_supply/switching_converter/buck/README.md) / [tps62172](../../navigation/functional_block/power_supply/switching_converter/buck/tps62172/README.md) / [example_0001](../functional_block_power_supply_switching_converter_buck_tps62172/example/example_0001/README.md)<br>↳ Input bypass · C1 10uF · VIN to GND | [U2 TPS62172](https://oom.lt/electronic_ic_power_management_buck_converter_3_3_volt_wson_8_texas_instruments_tps62172dsgr) · L1 2.2uH (unmatched) · [C1 10uF](https://oom.lt/electronic_capacitor_1210_10_micro_farad) · [C2 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) |

<a name="circuit-2"></a>
### Source selection · Q1 · DMG2307L-7

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Source selection · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=424502&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [source_selection](../../navigation/functional_block/power_supply/source_selection/README.md) / [example_0006](../functional_block_power_supply_source_selection/example/example_0006/README.md)<br>JP5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [Q1 DMG2307L-7](https://oom.lt/electronic_transistor_sot_23_mosfet_p_channel_enhancement_mode_30_volt_diodes_incorporated_dmg2307l_7) · [JP5 M031X03_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) · [R3 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |

<a name="circuit-3"></a>
### Secure element · U3 · ATSHA204-TSU

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Secure element · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=424502&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [security](../../navigation/functional_block/security/README.md) / [secure_element](../../navigation/functional_block/security/secure_element/README.md) / [atsha204](../../navigation/functional_block/security/secure_element/atsha204/README.md) / [example_0001](../functional_block_security_secure_element_atsha204/example/example_0001/README.md)<br>↳ Local bypass · C4 0.1uF · 3.3V to GND (inferred, 1.60 mm) | U3 ATSHA204-TSU (unmatched) · [R1 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B11 · Local bypass for U3 (inferred) · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=424502&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1169](../functional_block_power_supply_bypass/example/example_1169/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-4"></a>
### Rail bias · R2 · dnp

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Rail bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=424502&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1195](../functional_block_analog_rail_bias/example/example_1195/README.md) | R2 dnp (unmatched) |

<a name="circuit-5"></a>
### Power · JST · JP4 · 2 pads · 2 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Power · JST · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=424502&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [example_0049](../functional_block_connector_battery/example/example_0049/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [jst](../../navigation/functional_block/connector/power/jst/README.md) / [2_mm](../../navigation/functional_block/connector/power/jst/2_mm/README.md) | JP4 M02-JST-2-PTH-NO_SILK (unmatched) |

<a name="circuit-6"></a>
### Battery · JP3 · M02SMD

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Battery · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=424502&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [example_0050](../functional_block_connector_battery/example/example_0050/README.md) | JP3 M02SMD (unmatched) |

<a name="circuit-7"></a>
### Electric imp · U4 · ELECTRIC_IMP

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Electric imp · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=424502&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [electric_imp](../../navigation/functional_block/connector/electric_imp/README.md) / [example_0001](../functional_block_connector_electric_imp/example/example_0001/README.md) | U4 ELECTRIC_IMP (unmatched) |

<a name="circuit-8"></a>
### Power header · JP2 · 2 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Power header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=424502&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1729](../functional_block_connector_header/example/example_1729/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP2 M021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-9"></a>
### GPIO header · JP1 · 9 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B9 · GPIO header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=424502&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1730](../functional_block_connector_header/example/example_1730/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP1 M09NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) |

<a name="circuit-10"></a>
### USB · X1 · USBSMD

| Circuit and taxonomy | Components |
|---|---|
| [B10 · USB · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=424502&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0238](../functional_block_connector_usb/example/example_0238/README.md) | X1 USBSMD (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U2 VOS senses the 3.3V end of L1 with EN tied to VIN. JP4 pad 2 joins VBAT. JP5 exposes Q1 source, VIN and VUSB separately. U4 is an SD-style module socket.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

11 blocks · 64 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `3.3V` | reference_or_sense, supply | 9 | B1, B11, B9, B3, B4, B7 | 43.22 |
| `GND` | feedback, return | 17 | B1, B11, B9, B8, B6, B5, B2, B3, B7, B10 | 5.56 |
| `Net-(L1-1)` | switch_node | 2 | B1 | 2.86 |
| `VBAT` | supply | 3 | B6, B5, B2 | 12.13 |
| `VIN` | control, supply | 5 | B1, B8, B2 | 19.39 |
| `VUSB` | supply | 2 | B2, B10 | 20.76 |

Copper groups without assigned contact pairs are listed separately in the analysis.

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->
