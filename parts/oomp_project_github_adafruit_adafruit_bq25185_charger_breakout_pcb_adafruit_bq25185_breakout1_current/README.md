# Adafruit bq25185 Breakout rev B1

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_bq25185_charger_breakout_pcb_adafruit_bq25185_breakout1_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_bq25185_charger_breakout_pcb_adafruit_bq25185_breakout1_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **25 of 30 eligible references (83.3%)**. Those matches cover 14 distinct catalogue entries. The matcher excluded 75 other references. The PCB contains 69 footprints. The last render placed 16 component models. Check model coverage for CHG0, R9, D1, VBAT0, FAULT0, VSYSOK0, X3, D2, IC1, VSYS0. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2, C3, C4 | 3 | [`electronic_capacitor_0805_22_micro_farad`](https://oom.lt/electronic_capacitor_0805_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| CHG0 | 1 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| FAULT0 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| IC1 | 1 | [`electronic_ic_power_management_single_cell_linear_battery_charger_wson_10_texas_instruments_bq25185dlhr`](https://oom.lt/electronic_ic_power_management_single_cell_linear_battery_charger_wson_10_texas_instruments_bq25185dlhr) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |
| JP1, JP7 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2, R3 | 3 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4, R7, R12 | 3 | [`electronic_resistor_0603_5100_ohm`](https://oom.lt/electronic_resistor_0603_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5, R6 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R8 | 1 | [`electronic_resistor_0603_13000_ohm`](https://oom.lt/electronic_resistor_0603_13000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R10 | 1 | [`electronic_resistor_0603_300_ohm`](https://oom.lt/electronic_resistor_0603_300_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R11 | 1 | [`electronic_resistor_0603_1200_ohm`](https://oom.lt/electronic_resistor_0603_1200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$11, U$16, U$18, U$19 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| VSYSOK0 | 1 | [`electronic_led_0805_green`](https://oom.lt/electronic_led_0805_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| X3 | 1 | [`electronic_connector_usb_c_surface_mount_16_pin_korean_hroparts_elec_typec31m12`](https://oom.lt/electronic_connector_usb_c_surface_mount_16_pin_korean_hroparts_elec_typec31m12) | Catalogue order code or supplier number, footprint and pad count agree. | unmatched |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | MBRX120 | SOD-123FL | Component family was inferred, but package size was not. |
| D2 | MBRX120 | SOD-123FL | Component family was inferred, but package size was not. |
| R9 | 600 | 0603-NO | The exact normalized component is not present in the OOMP parts directory. |
| VBAT0 | JST2PH | JSTPH2_BATT | No supported OOMP component family could be inferred. |
| VSYS0 | JST2PH | JSTPH2_BATT | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **246 DRC violations** (92 errors and 154 warnings) and **40 unconnected items**. 10 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-bq25185-Charger-Breakout-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=917c75) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_bq25185_charger_breakout_pcb_adafruit_bq25185_breakout1_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [power](../../navigation/board_pattern/power/README.md) / [battery](../../navigation/board_pattern/power/battery/README.md) / [charger](../../navigation/board_pattern/power/battery/charger/README.md) / [example_0018](../board_pattern_power_battery_charger/example/example_0018/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit bq25185 Breakout1 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0524/README.md) |

[Charger](#circuit-1) | [Diode or](#circuit-2) | [Charge program](#circuit-3) | [Voltage select](#circuit-4) | [Temperature sense](#circuit-5) | [Charge status](#circuit-6) | [Indicator](#circuit-7) | [USB](#circuit-8) | [Enable bias](#circuit-9) | [Power · JST PH](#circuit-10) | [Data only header](#circuit-11) | [Power header](#circuit-12) | [USB](#circuit-13)

<a name="circuit-1"></a>
### Charger · IC1 · BQ25185

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Charger · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=917c75&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [bq25185](../../navigation/functional_block/battery/charger/bq25185/README.md) / [example_0001](../functional_block_battery_charger_bq25185/example/example_0001/README.md)<br>↳ Local bypass · C4 22uF · VBAT to GND | [IC1 BQ25185](https://oom.lt/electronic_ic_power_management_single_cell_linear_battery_charger_wson_10_texas_instruments_bq25185dlhr) · [C2 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) · [C4 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) · [C3 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) |

<a name="circuit-2"></a>
### Diode or · D1 · MBRX120

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Diode or · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=917c75&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [diode_or](../../navigation/functional_block/power_supply/diode_or/README.md) / [example_0004](../functional_block_power_supply_diode_or/example/example_0004/README.md) | D1 MBRX120 (unmatched) · D2 MBRX120 (unmatched) |

<a name="circuit-3"></a>
### Charge program · R9 · 600

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Charge program · R9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=917c75&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charge_program](../../navigation/functional_block/battery/charge_program/README.md) / [example_0006](../functional_block_battery_charge_program/example/example_0006/README.md) | R9 600 (unmatched) · SJ3 SOLDERJUMPER_CLOSED (unmatched) · [R10 300](https://oom.lt/electronic_resistor_0603_300_ohm) · SJ4 SOLDERJUMPER (unmatched) · [R11 1200](https://oom.lt/electronic_resistor_0603_1200_ohm) · SJ5 SOLDERJUMPER (unmatched) |

<a name="circuit-4"></a>
### Voltage select · R8 · 13K

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Voltage select · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=917c75&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [voltage_select](../../navigation/functional_block/configuration/voltage_select/README.md) / [example_0001](../functional_block_configuration_voltage_select/example/example_0001/README.md) | [R8 13K](https://oom.lt/electronic_resistor_0603_13000_ohm) · SJ2 SOLDERJUMPER_CLOSED (unmatched) · [R12 5.1K](https://oom.lt/electronic_resistor_0603_5100_ohm) · SJ6 SOLDERJUMPER (unmatched) |

<a name="circuit-5"></a>
### Temperature sense · R5 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Temperature sense · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=917c75&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [temperature_sense](../../navigation/functional_block/battery/temperature_sense/README.md) / [example_0003](../functional_block_battery_temperature_sense/example/example_0003/README.md) | [R5 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · SJ1 SOLDERJUMPER_CLOSED (unmatched) |

<a name="circuit-6"></a>
### Charge status · ORANGE · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Charge status · CHG0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=917c75&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [charge](../../navigation/functional_block/indicator/status/charge/README.md) / [example_0005](../functional_block_indicator_status_charge/example/example_0005/README.md) | [CHG0 ORANGE](https://oom.lt/electronic_led_0805) · [R1 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B7 · Charge status · FAULT0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=917c75&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [charge](../../navigation/functional_block/indicator/status/charge/README.md) / [example_0006](../functional_block_indicator_status_charge/example/example_0006/README.md) | [FAULT0 RED](https://oom.lt/electronic_led_0805_red) · [R2 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-7"></a>
### Indicator · VSYSOK0 · GREEN

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Indicator · VSYSOK0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=917c75&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0023](../functional_block_indicator_status_power/example/example_0023/README.md) | [VSYSOK0 GREEN](https://oom.lt/electronic_led_0805_green) · [R3 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-8"></a>
### USB · 2 × 5.1K

| Circuit and taxonomy | Components |
|---|---|
| [B9 · USB · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=917c75&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [cc_pulldown](../../navigation/functional_block/communication/usb/cc_pulldown/README.md) / [example_0001](../functional_block_communication_usb_cc_pulldown/example/example_0001/README.md) | [R4 5.1K](https://oom.lt/electronic_resistor_0603_5100_ohm) |
| [B10 · USB · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=917c75&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [cc_pulldown](../../navigation/functional_block/communication/usb/cc_pulldown/README.md) / [example_0002](../functional_block_communication_usb_cc_pulldown/example/example_0002/README.md) | [R7 5.1K](https://oom.lt/electronic_resistor_0603_5100_ohm) |

<a name="circuit-9"></a>
### Enable bias · R6 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Enable bias · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=917c75&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [enable_bias](../../navigation/functional_block/configuration/enable_bias/README.md) / [example_0003](../functional_block_configuration_enable_bias/example/example_0003/README.md) | [R6 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-10"></a>
### Power · JST PH · 2 × 2 pads · 2 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Power · JST PH · VBAT0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=917c75&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [example_0009](../functional_block_connector_battery/example/example_0009/README.md)<br>VBAT0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [jst](../../navigation/functional_block/connector/power/jst/README.md) / [ph](../../navigation/functional_block/connector/power/jst/ph/README.md) / [2_mm](../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | VBAT0 JST2PH (unmatched) |
| [B15 · Power · JST PH · VSYS0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=917c75&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [example_0006](../functional_block_connector_power/example/example_0006/README.md)<br>VSYS0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [jst](../../navigation/functional_block/connector/power/jst/README.md) / [ph](../../navigation/functional_block/connector/power/jst/ph/README.md) / [2_mm](../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | VSYS0 JST2PH (unmatched) |

<a name="circuit-11"></a>
### Data only header · JP7 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Data only header · JP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=917c75&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0291](../functional_block_connector_header/example/example_0291/README.md)<br>JP7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP7 HEADER-1X676MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-12"></a>
### Power header · JP1 · 6 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Power header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=917c75&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0292](../functional_block_connector_header/example/example_0292/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP1 HEADER-1X6OVALWAVE](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-13"></a>
### USB · X3 · USBC

| Circuit and taxonomy | Components |
|---|---|
| [B16 · USB · X3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=917c75&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0030](../functional_block_connector_usb/example/example_0030/README.md) | [X3 USBC](https://oom.lt/electronic_connector_usb_c_surface_mount_16_pin_korean_hroparts_elec_typec31m12) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Schematic bytes match the sibling BQ25185 breakout. PCB bytes differ. VBAT0.2 and VSYS0.2 reach VBAT and the net labelled 5.0V respectively. Both pad 1 returns are grounded. STAT2 reaches CHG0 and STAT1 FAULT0. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

16 blocks · 99 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `/CE` | control | 3 | B1, B13, B11 | 18.67 |
| `5.0V` | supply | 7 | B1, B6, B7, B14, B15, B8 | 58.43 |
| `GND` | return | 26 | B1, B14, B8, B9, B5, B11, B10, B4, B3, B12, B15, B16 | 14.87 |
| `ISET` | control | 5 | B1, B13, B3 | 20.72 |
| `STAT1` | control | 3 | B1, B13, B7 | 29.64 |
| `STAT2` | control | 3 | B1, B13, B6 | 36.70 |
| `THERM` | control | 3 | B1, B13, B5 | 19.52 |
| `USB` | supply | 3 | B2, B16 | 8.45 |
| `VBAT` | supply | 4 | B1, B14, B12 | 32.48 |
| `VBUS` | supply | 4 | B1, B2 | 22.81 |
| `VSET` | control | 4 | B1, B13, B4 | 28.94 |

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->
