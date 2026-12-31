# CAD/V1.1.1/Senzor_prepreke_TCRT5000L

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_soldered_electronics_obstacle_sensor_tcrt5000_breakout_hardware_design_sensor_obstacle_tcrt5000_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **12 of 13 eligible references (92.3%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 22 other references. The PCB contains 26 footprints. The last render placed 9 component models. Check model coverage for —, —, —, R2, —, —, —, —, U1. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | [`electronic_led_0402`](https://oom.lt/electronic_led_0402) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| H1, H2 | 2 | [`mechanical_mounting_hole_3_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| K1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1 | 1 | [`electronic_resistor_0603_300_ohm`](https://oom.lt/electronic_resistor_0603_300_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R4 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5 | 1 | [`electronic_resistor_0402_2200_ohm`](https://oom.lt/electronic_resistor_0402_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U1 | 1 | [`electronic_sensor_tcrt5000_4_pin_vishay_tcrt5000l`](https://oom.lt/electronic_sensor_tcrt5000_4_pin_vishay_tcrt5000l) | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| U2 | 1 | [`electronic_ic_logic_comparator_soic_8_lm393`](https://oom.lt/electronic_ic_logic_comparator_soic_8_lm393) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| R2 | tc33x-2-103e | e-radionica.com footprinti:tc33x-2-103e | PCB pad count or mounting type conflicts with the inferred part. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/SolderedElectronics/Obstacle-sensor-TCRT5000-breakout-hardware-design)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abd0ec) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_soldered_electronics_obstacle_sensor_tcrt5000_breakout_hardware_design_sensor_obstacle_tcrt5000_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [optical](../../navigation/board_pattern/sensor/optical/README.md) / [reflective](../../navigation/board_pattern/sensor/optical/reflective/README.md) / [example_0006](../board_pattern_sensor_optical_reflective/example/example_0006/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Obstacle Sensor TCRT5000 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0556/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0619/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0623/README.md) |

[Optical sensor](#circuit-1) | [Comparator](#circuit-2) | [Activity](#circuit-3) | [Power and data header](#circuit-4)

<a name="circuit-1"></a>
### Optical sensor · U1 · tcrt5000L

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Optical sensor · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abd0ec&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [optical](../../navigation/functional_block/sensor/optical/README.md) / [tcrt5000](../../navigation/functional_block/sensor/optical/tcrt5000/README.md) / [example_0001](../functional_block_sensor_optical_tcrt5000/example/example_0001/README.md) | [U1 tcrt5000L](https://oom.lt/electronic_sensor_tcrt5000_4_pin_vishay_tcrt5000l) · [R1 300R](https://oom.lt/electronic_resistor_0603_300_ohm) · [R3 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-2"></a>
### Comparator · U2 · LM393

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Comparator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abd0ec&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [comparator](../../navigation/functional_block/analog/comparator/README.md) / [adjustable](../../navigation/functional_block/analog/comparator/adjustable/README.md) / [lm393](../../navigation/functional_block/analog/comparator/adjustable/lm393/README.md) / [example_0003](../functional_block_analog_comparator_adjustable_lm393/example/example_0003/README.md)<br>↳ Local bypass · C2 100n · 5V to GND | [U2 LM393](https://oom.lt/electronic_ic_logic_comparator_soic_8_lm393) · R2 tc33x-2-103e (unmatched) · [R4 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [C1 100n](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C2 100n](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-3"></a>
### Activity · D1 · purple

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Activity · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abd0ec&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0354](../functional_block_indicator_activity/example/example_0354/README.md) | [D1 purple](https://oom.lt/electronic_led_0402) · [R5 2k2](https://oom.lt/electronic_resistor_0402_2200_ohm) |

<a name="circuit-4"></a>
### Power and data header · K1 · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Power and data header · K1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abd0ec&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1316](../functional_block_connector_header/example/example_1316/README.md)<br>K1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [K1 HEADER_MALE_4X1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U1 collector and R3 meet A0. R1 feeds the emitter LED. Both U1 cathode and E return to GND. LM393 pin 3 reads A0 and pin 2 reads the R2 wiper. D0 drives a separate indicator branch.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

4 blocks · 33 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [K1](oomp_normalized/presentation/functional_blocks.html#B4) | Reflectance and threshold | A0 taps the TCRT5000L collector and R3. D0 reaches U2 pin 1 with R4 pull-up and the LED branch. Pins 1 and 4 carry GND and 5V. |

### Signal connections

Each row follows one net. Length covers all track segments on that net, excluding arcs, zones and via barrels.

| Contact | Signal | Direct contacts | Resistor and capacitor branches | Track mm |
|---|---|---|---|---:|
| K1.2 | A0 | U1.Coll, U2.3 (1_IN+) | C1 100n to GND, R3 10k to 5V | 35.30 |
| K1.3 | D0 | U2.1 (1_OUT) | R4 10k to 5V, R5 2k2 to Net-(D1-A) | 21.73 |
<!-- catalogue-blocks:end -->
