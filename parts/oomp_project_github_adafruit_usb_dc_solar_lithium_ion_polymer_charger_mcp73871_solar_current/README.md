# MCP73871_Solar

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_usb_dc_solar_lithium_ion_polymer_charger_mcp73871_solar_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_usb_dc_solar_lithium_ion_polymer_charger_mcp73871_solar_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **19 of 28 eligible references (67.9%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 30 other references. The PCB contains 35 footprints. The last render placed 15 component models. Check model coverage for D2, CHRG/LBO0, D1, C4, LOAD0, CN1, DONE0, R11, PWR0, IC1, CN4, THERM0, BATT0.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3 | 3 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| CHRG/LBO0 | 1 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| DONE0 | 1 | [`electronic_led_0805_green`](https://oom.lt/electronic_led_0805_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| JP1, JP2, JP3, JP4 | 4 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| PWR0 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R2 | 1 | [`electronic_resistor_0805_270000_ohm`](https://oom.lt/electronic_resistor_0805_270000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R12 | 2 | [`electronic_resistor_0805_100000_ohm`](https://oom.lt/electronic_resistor_0805_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5, R8, R9, R10 | 4 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R11 | 1 | [`electronic_resistor_0805_2000_ohm`](https://oom.lt/electronic_resistor_0805_2000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| RT2 | 1 | [`electronic_resistor_0805_150000_ohm`](https://oom.lt/electronic_resistor_0805_150000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BATT0 | JST_2PIN-SMT-RA | JST-PH-2-SMT-RA | No supported OOMP component family could be inferred. |
| C4 | 4700uF/10V | E5-13 | Component family was inferred, but package size was not. |
| CN1 | DCIN | DCJACK_1.3MM_PTH | Component family was inferred, but package size was not. |
| CN4 | USBMINIB | USB-MINIB | Component family was inferred, but package size was not. |
| D1 | MBR120VLSFT1G | SOD-123 | Component family was inferred, but package size was not. |
| D2 | 0 ohm | R0805 | The component value could not be normalized into an OOMP ID. |
| IC1 | MCP73871 | QFN20_4MM | No supported OOMP component family could be inferred. |
| LOAD0 | JST_2PIN-SMT-RA | JST-PH-2-SMT-RA | No supported OOMP component family could be inferred. |
| THERM0 | 10K | 0805-THM | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **104 DRC violations** (50 errors and 54 warnings) and **26 unconnected items**. 12 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/USB-DC-Solar-Lithium-Ion-Polymer-charger)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95d659) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_usb_dc_solar_lithium_ion_polymer_charger_mcp73871_solar_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [power](../../navigation/board_pattern/power/README.md) / [battery](../../navigation/board_pattern/power/battery/README.md) / [charger](../../navigation/board_pattern/power/battery/charger/README.md) / [example_0020](../board_pattern_power_battery_charger/example/example_0020/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="MCP73871 Solar modules">](oomp_normalized/presentation/module_square.svg)

**Still to verify** · Binary Eagle source. Exported schematic and copper only, original terminal groups unverified. &#124; D2 lands outside the board. Original Eagle terminal groups require a readable source.

[Activity](#circuit-1) | [Capacitor](#circuit-2) | [Diode](#circuit-3) | [Rail bias](#circuit-4) | [Resistor](#circuit-5) | [Charger](#circuit-6) | [Barrel](#circuit-7) | [Power · JST PH](#circuit-8) | [Power header](#circuit-9) | [Data only header](#circuit-10) | [Jst](#circuit-11) | [USB](#circuit-12) | [VCC rail bypass](#circuit-13)

<a name="circuit-1"></a>
### Activity · GREEN · ORANGE + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Activity · DONE0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95d659&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0214](../functional_block_indicator_activity/example/example_0214/README.md) | [DONE0 GREEN](https://oom.lt/electronic_led_0805_green) · [R9 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |
| [B2 · Activity · CHRG/LBO0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95d659&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0215](../functional_block_indicator_activity/example/example_0215/README.md) | [CHRG/LBO0 ORANGE](https://oom.lt/electronic_led_0805) · [R8 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |
| [B3 · Activity · PWR0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95d659&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0216](../functional_block_indicator_activity/example/example_0216/README.md) | [PWR0 RED](https://oom.lt/electronic_led_0805_red) · [R10 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |

<a name="circuit-2"></a>
### Capacitor · 2 × 10uF

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Capacitor · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95d659&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0338](../functional_block_analog_capacitor/example/example_0338/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B5 · Capacitor · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95d659&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0339](../functional_block_analog_capacitor/example/example_0339/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-3"></a>
### Diode · D1 · MBR120VLSFT1G

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Diode · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95d659&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0195](../functional_block_analog_diode/example/example_0195/README.md) | D1 MBR120VLSFT1G (unmatched) |

<a name="circuit-4"></a>
### Rail bias · 2 × 100K · 270K + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Rail bias · R12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95d659&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0429](../functional_block_analog_rail_bias/example/example_0429/README.md) | [R12 100K](https://oom.lt/electronic_resistor_0805_100000_ohm) |
| [B8 · Rail bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95d659&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0431](../functional_block_analog_rail_bias/example/example_0431/README.md) | [R3 100K](https://oom.lt/electronic_resistor_0805_100000_ohm) |
| [B9 · Rail bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95d659&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0432](../functional_block_analog_rail_bias/example/example_0432/README.md) | [R2 270K](https://oom.lt/electronic_resistor_0805_270000_ohm) |
| [B10 · Rail bias · R11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95d659&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0430](../functional_block_analog_rail_bias/example/example_0430/README.md) | [R11 2K](https://oom.lt/electronic_resistor_0805_2000_ohm) |

<a name="circuit-5"></a>
### Resistor · 0 ohm · 10K + 2 more

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Resistor · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95d659&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0220](../functional_block_analog_resistor/example/example_0220/README.md) | D2 0 ohm (unmatched) |
| [B12 · Resistor · THERM0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95d659&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0221](../functional_block_analog_resistor/example/example_0221/README.md) | THERM0 10K (unmatched) |
| [B13 · Resistor · RT2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95d659&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0222](../functional_block_analog_resistor/example/example_0222/README.md) | [RT2 150K](https://oom.lt/electronic_resistor_0805_150000_ohm) |
| [B14 · Resistor · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95d659&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0223](../functional_block_analog_resistor/example/example_0223/README.md) | [R5 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |

<a name="circuit-6"></a>
### Charger · IC1 · MCP73871

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Charger · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95d659&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [example_0017](../functional_block_battery_charger/example/example_0017/README.md) | IC1 MCP73871 (unmatched) |

<a name="circuit-7"></a>
### Barrel · CN1 · DCIN

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Barrel · CN1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95d659&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [barrel](../../navigation/functional_block/connector/barrel/README.md) / [example_0003](../functional_block_connector_barrel/example/example_0003/README.md) | CN1 DCIN (unmatched) |

<a name="circuit-8"></a>
### Power · JST PH · BATT0 · 2 pads · 2 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Power · JST PH · BATT0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95d659&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [example_0021](../functional_block_connector_battery/example/example_0021/README.md)<br>BATT0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [jst](../../navigation/functional_block/connector/power/jst/README.md) / [ph](../../navigation/functional_block/connector/power/jst/ph/README.md) / [2_mm](../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | BATT0 JST_2PIN-SMT-RA (unmatched) |

<a name="circuit-9"></a>
### Power header · 3 × 2 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Power header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95d659&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0732](../functional_block_connector_header/example/example_0732/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP4 BATT](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B19 · Power header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95d659&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0733](../functional_block_connector_header/example/example_0733/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP1 DCIN](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B20 · Power header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95d659&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0734](../functional_block_connector_header/example/example_0734/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP3 LOAD](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-10"></a>
### Data only header · JP2 · 2 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Data only header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95d659&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0735](../functional_block_connector_header/example/example_0735/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP2 STATUS](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-11"></a>
### Jst · LOAD0 · 2 pads · 2 mm

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Jst · LOAD0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95d659&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [example_0041](../functional_block_connector_jst/example/example_0041/README.md)<br>LOAD0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [jst](../../navigation/functional_block/connector/unclassified/jst/README.md) / [ph](../../navigation/functional_block/connector/unclassified/jst/ph/README.md) / [2_mm](../../navigation/functional_block/connector/unclassified/jst/ph/2_mm/README.md) | LOAD0 JST_2PIN-SMT-RA (unmatched) |

<a name="circuit-12"></a>
### USB · CN4 · USBMINIB

| Circuit and taxonomy | Components |
|---|---|
| [B23 · USB · CN4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95d659&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0105](../functional_block_connector_usb/example/example_0105/README.md) | CN4 USBMINIB (unmatched) |

<a name="circuit-13"></a>
### VCC rail bypass · 10uF/10V · 4700uF/10V

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B24 · VCC rail bypass · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95d659&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0544](../functional_block_power_supply_bypass/example/example_0544/README.md) | [C3 10uF/10V](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B25 · VCC rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95d659&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0545](../functional_block_power_supply_bypass/example/example_0545/README.md) | C4 4700uF/10V (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Binary source. D2 sits outside the 45 by 38 mm outline at y 51.97. Verify assembly. IC1 separates OUT1 and BATT.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

25 blocks · 79 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Binary Eagle source. Exported schematic and copper only, original terminal groups unverified. | D2 lands outside the board. Original Eagle terminal groups require a readable source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP4](oomp_normalized/presentation/functional_blocks.html#B18) | Cell access | BATT to IC1. GND to IC1. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B19) | VCC supply | GND to IC1. VCC to IC1. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B20) | Load output | GND to IC1. Net-(IC1-OUT1) to IC1. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B21) | Charge status | STAT1/LBO and STAT2 share IC1. Check indicator loads. |
<!-- catalogue-blocks:end -->
