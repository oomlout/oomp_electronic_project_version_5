# CAD/V1.1.1/MQ Breakout

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_soldered_electronics_co_flammable_gasses_sensor_mq9_breakout_hardware_design_sensor_gas_mq9_breakout_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_soldered_electronics_co_flammable_gasses_sensor_mq9_breakout_hardware_design_sensor_gas_mq9_breakout_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Front pin labels | Back pin labels |
| :---: | :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) | ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **11 of 12 eligible references (91.7%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 37 other references. The PCB contains 39 footprints. The last render placed 8 component models. Check model coverage for —, U1, —, —, —, —, R2, —, —, —, —, —, —, —, —, —, —, —, —, —, —, —, —. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | [`electronic_led_0402`](https://oom.lt/electronic_led_0402) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| H1, H2 | 2 | [`mechanical_mounting_hole_3_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| K1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R3 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4 | 1 | [`electronic_resistor_0402_2200_ohm`](https://oom.lt/electronic_resistor_0402_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U1 | 1 | [`electronic_sensor_mq_6_pin`](https://oom.lt/electronic_sensor_mq_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| U2 | 1 | [`electronic_ic_logic_comparator_soic_8_lm393`](https://oom.lt/electronic_ic_logic_comparator_soic_8_lm393) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| R2 | TC33X-2-103E | e-radionica.com footprinti:tc33x-2-103e | PCB pad count or mounting type conflicts with the inferred part. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **50 DRC violations** (17 errors and 33 warnings) and **0 unconnected items**. 3 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/SolderedElectronics/CO--flammable-gasses-sensor-MQ9-breakout-hardware-design)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63c019) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_soldered_electronics_co_flammable_gasses_sensor_mq9_breakout_hardware_design_sensor_gas_mq9_breakout_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [gas](../../navigation/board_pattern/sensor/gas/README.md) / [multi_gas](../../navigation/board_pattern/sensor/gas/multi_gas/README.md) / [example_0004](../board_pattern_sensor_gas_multi_gas/example/example_0004/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="MQ9 Breakout modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0318/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0355/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0362/README.md) |

[Power and data header](#circuit-1) | [Gas sensor](#circuit-2) | [Comparator](#circuit-3) | [D0 indicator](#circuit-4)

<a name="circuit-1"></a>
### Power and data header · K1 · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Power and data header · K1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63c019&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1312](../functional_block_connector_header/example/example_1312/README.md)<br>K1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [K1 HEADER_MALE_4X1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-2"></a>
### Gas sensor · U1 · MQ-X

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Gas sensor · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63c019&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [gas](../../navigation/functional_block/sensor/gas/README.md) / [mq_series](../../navigation/functional_block/sensor/gas/mq_series/README.md) / [example_0001](../functional_block_sensor_gas_mq_series/example/example_0001/README.md) | [U1 MQ-X](https://oom.lt/electronic_sensor_mq_6_pin) · [R1 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-3"></a>
### Comparator · U2 · LM393

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Comparator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63c019&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [comparator](../../navigation/functional_block/analog/comparator/README.md) / [adjustable](../../navigation/functional_block/analog/comparator/adjustable/README.md) / [lm393](../../navigation/functional_block/analog/comparator/adjustable/lm393/README.md) / [example_0002](../functional_block_analog_comparator_adjustable_lm393/example/example_0002/README.md)<br>↳ Local bypass · C2 0.1uF · 5V to GND | [U2 LM393](https://oom.lt/electronic_ic_logic_comparator_soic_8_lm393) · R2 TC33X-2-103E (unmatched) · [R3 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-4"></a>
### D0 indicator · D1 · purple

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · D0 indicator · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63c019&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [output](../../navigation/functional_block/indicator/status/output/README.md) / [example_0001](../functional_block_indicator_status_output/example/example_0001/README.md) | [D1 purple](https://oom.lt/electronic_led_0402) · [R4 2k2](https://oom.lt/electronic_resistor_0402_2200_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

MQ-X matches the 8a0ace terminal groups. U1 heater pins 2 and 5 span 5V and GND. Pins 4 and 6 feed the 10k load and LM393 input on AO. D0 shares R3 and the LED. The project name alone does not identify the fitted gas sensor.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

4 blocks · 33 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm markings and fitted part identity independently of the matching CAD.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [K1](oomp_normalized/presentation/functional_blocks.html#B1) | MQ analog and threshold outputs | AO taps U1 pins 4 and 6 and the R1 load. D0 is the LM393 output with R3 pull-up and LED branch. Pins 1 and 4 carry GND and 5V. |

### Signal connections

Each row follows one net. Length covers all track segments on that net, excluding arcs, zones and via barrels.

| Contact | Signal | Direct contacts | Resistor and capacitor branches | Track mm |
|---|---|---|---|---:|
| K1.2 | AO | U1.4 (B), U1.6 (B), U2.3 (1_IN+) | C1 0.1uF to GND, R1 10k to GND | 34.13 |
| K1.3 | D0 | U2.1 (1_OUT) | R3 10k to 5V, R4 2k2 to Net-(D1-A) | 29.69 |
<!-- catalogue-blocks:end -->
