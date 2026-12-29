# Hardware/ACS723_Low_Current_Sensor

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

OOMP matched **11 of 16 eligible references (68.8%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 24 other references. The PCB contains 26 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_100_pico_farad`](https://oom.lt/electronic_capacitor_0603_100_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3, C4 | 3 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5 | 1 | [`electronic_capacitor_0603_1_nano_farad`](https://oom.lt/electronic_capacitor_0603_1_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_22000_ohm`](https://oom.lt/electronic_resistor_0603_22000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U2 | 1 | [`electronic_ic_amplifier_operational_amplifier_sot_23_5_texas_instruments_opa344`](https://oom.lt/electronic_ic_amplifier_operational_amplifier_sot_23_5_texas_instruments_opa344) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | CONN_01SMTSO-256-ET-0.165DIA | SMTSO-256-ET-0.165DIA | Component family was inferred, but package size was not. |
| J2 | CONN_01SMTSO-256-ET-0.165DIA | SMTSO-256-ET-0.165DIA | Component family was inferred, but package size was not. |
| U1 | ACS723 | SO08 | No supported OOMP component family could be inferred. |
| VR1 | 10k | TRIMPOT-SMD-TC33X | No supported OOMP component family could be inferred. |
| VR2 | 10k | TRIMPOT-SMD-TC33X | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Current_Sensor_Breakout-ACS723-Low_Current)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e9043f) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_current_sensor_breakout_acs723_low_current_acs723_low_current_sensor_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [current](../../navigation/board_pattern/sensor/current/README.md) / [example_0019](../board_pattern_sensor_current/example/example_0019/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="ACS723 Low Current Sensor modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0836/README.md) |

[Current sensor](#circuit-1) | [Amplifier](#circuit-2) | [Mode](#circuit-3) | [Electrical standoff](#circuit-4) | [Data only header](#circuit-5) | [Power and data header](#circuit-6)

<a name="circuit-1"></a>
### Current sensor · U1 · ACS723

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Current sensor · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e9043f&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [current](../../navigation/functional_block/sensor/current/README.md) / [acs723](../../navigation/functional_block/sensor/current/acs723/README.md) / [example_0002](../functional_block_sensor_current_acs723/example/example_0002/README.md)<br>↳ Local bypass · C3 0.1uF · VCC to GND<br>↳ Local bypass · C4 0.1uF · VCC to GND | U1 ACS723 (unmatched) · [C5 1nF](https://oom.lt/electronic_capacitor_0603_1_nano_farad) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-2"></a>
### Amplifier · U2 · OPA344

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Amplifier · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e9043f&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [amplifier](../../navigation/functional_block/analog/amplifier/README.md) / [opa344](../../navigation/functional_block/analog/amplifier/opa344/README.md) / [example_0003](../functional_block_analog_amplifier_opa344/example/example_0003/README.md) | [U2 OPA344](https://oom.lt/electronic_ic_amplifier_operational_amplifier_sot_23_5_texas_instruments_opa344) · [R2 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · VR1 10k (unmatched) · [R1 22k](https://oom.lt/electronic_resistor_0603_22000_ohm) · [C1 100pF](https://oom.lt/electronic_capacitor_0603_100_pico_farad) · VR2 10k (unmatched) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-3"></a>
### Mode · JP1 · JUMPER-SMT_2_NO_SILK

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Mode · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e9043f&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [mode](../../navigation/functional_block/configuration/mode/README.md) / [example_0063](../functional_block_configuration_mode/example/example_0063/README.md) | JP1 JUMPER-SMT_2_NO_SILK (unmatched) · [R5 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |

<a name="circuit-4"></a>
### Electrical standoff · 2 × CONN_01SMTSO-256-ET-0.165DIA

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Electrical standoff · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e9043f&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [electrical_standoff](../../navigation/functional_block/connector/electrical_standoff/README.md) / [example_0027](../functional_block_connector_electrical_standoff/example/example_0027/README.md) | J1 CONN_01SMTSO-256-ET-0.165DIA (unmatched) |
| [B5 · Electrical standoff · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e9043f&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [electrical_standoff](../../navigation/functional_block/connector/electrical_standoff/README.md) / [example_0028](../functional_block_connector_electrical_standoff/example/example_0028/README.md) | J2 CONN_01SMTSO-256-ET-0.165DIA (unmatched) |

<a name="circuit-5"></a>
### Data only header · J3 · 2 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Data only header · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e9043f&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2848](../functional_block_connector_header/example/example_2848/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [J3 CONN_021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-6"></a>
### Power and data header · JP3 · 3 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Power and data header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e9043f&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2849](../functional_block_connector_header/example/example_2849/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP3 M03PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J1 and J2 are current standoffs. VIOUT goes to R2/VR1 and C5. OPA344 feedback R1/C1 returns VO to −IN. VR2/C2 set +IN bias. JP1 can ground BW_SEL against R5. Both C3/C4 are by U1.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

7 blocks · 44 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J3](oomp_normalized/presentation/functional_blocks.html#B6) | Current path | Pin 1 joins J2 and U1 IP− pins 3/4. Pin 2 joins J1 and U1 IP+ pins 1/2. Separate from VO. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B7) | Amplified current output | Pin 2 is VO at U2 OUT after gain and offset adjustment. Pins 1 and 3 are VCC and GND. |

### Signal connections

Each row follows one net. Length covers all track segments on that net, excluding arcs, zones and via barrels.

| Contact | Signal | Direct contacts | Resistor and capacitor branches | Track mm |
|---|---|---|---|---:|
| J3.2 | IP+ | J1.P$1 (1), U1.1 (IP+), U1.2 (IP+) | — | 14.13 |
| J3.1 | IP- | J2.P$1 (1), U1.3 (IP-), U1.4 (IP-) | — | 13.41 |
| JP3.2 | VO | U2.1 (OUT) | C1 100pF to Net-(U2A--IN), R1 22k to Net-(U2A--IN) | 11.54 |
<!-- catalogue-blocks:end -->
