# Hardware/SparkFun_ACS712LowCurrentSensorBoard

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

OOMP matched **14 of 16 eligible references (87.5%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 16 other references. The PCB contains 19 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0402_100_pico_farad`](https://oom.lt/electronic_capacitor_0402_100_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3, C4 | 3 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5 | 1 | [`electronic_capacitor_0402_1_nano_farad`](https://oom.lt/electronic_capacitor_0402_1_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP2, JP4, JP5 | 4 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0402_47000_ohm`](https://oom.lt/electronic_resistor_0402_47000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U1 | 1 | [`electronic_ic_sensor_hall_effect_current_sensor_soic_8_allegro_acs712`](https://oom.lt/electronic_ic_sensor_hall_effect_current_sensor_soic_8_allegro_acs712) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U2 | 1 | [`electronic_ic_amplifier_operational_amplifier_sot_23_5_texas_instruments_opa344`](https://oom.lt/electronic_ic_amplifier_operational_amplifier_sot_23_5_texas_instruments_opa344) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| R3 | TRIMPOTSMD | TRIMPOT-3MM | PCB pad count or mounting type conflicts with the inferred part. |
| R4 | TRIMPOTSMD | TRIMPOT-3MM | PCB pad count or mounting type conflicts with the inferred part. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Low_Current_Sensor_Breakout-ACS712)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=995e57) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_low_current_sensor_breakout_acs712_spark_fun_acs712_low_current_sensor_board_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [current](../../navigation/board_pattern/sensor/current/README.md) / [example_0012](../board_pattern_sensor_current/example/example_0012/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun ACS712 Low Current Sensor Board modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0556/README.md) |

[Current sensor](#circuit-1) | [Amplifier](#circuit-2) | [Data only header](#circuit-3) | [Power and data header](#circuit-4)

<a name="circuit-1"></a>
### Current sensor · U1 · ACS712

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Current sensor · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=995e57&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [current](../../navigation/functional_block/sensor/current/README.md) / [acs712](../../navigation/functional_block/sensor/current/acs712/README.md) / [example_0002](../functional_block_sensor_current_acs712/example/example_0002/README.md)<br>↳ Local bypass · C4 0.1uF · 5V to GND | [U1 ACS712](https://oom.lt/electronic_ic_sensor_hall_effect_current_sensor_soic_8_allegro_acs712) · [C5 1nF](https://oom.lt/electronic_capacitor_0402_1_nano_farad) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-2"></a>
### Amplifier · U2 · OPA344

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Amplifier · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=995e57&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [amplifier](../../navigation/functional_block/analog/amplifier/README.md) / [opa344](../../navigation/functional_block/analog/amplifier/opa344/README.md) / [example_0002](../functional_block_analog_amplifier_opa344/example/example_0002/README.md) | [U2 OPA344](https://oom.lt/electronic_ic_amplifier_operational_amplifier_sot_23_5_texas_instruments_opa344) · [R2 1K](https://oom.lt/electronic_resistor_0402_1000_ohm) · R3 TRIMPOTSMD (unmatched) · [R1 47K](https://oom.lt/electronic_resistor_0402_47000_ohm) · [C1 100pF](https://oom.lt/electronic_capacitor_0402_100_pico_farad) · R4 TRIMPOTSMD (unmatched) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-3"></a>
### Data only header · 4 × 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Data only header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=995e57&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2420](../functional_block_connector_header/example/example_2420/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [JP4 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B4 · Data only header · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=995e57&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2421](../functional_block_connector_header/example/example_2421/README.md)<br>JP5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [JP5 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B5 · Data only header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=995e57&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2422](../functional_block_connector_header/example/example_2422/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [JP1 M01PTH_2MM](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B6 · Data only header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=995e57&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2423](../functional_block_connector_header/example/example_2423/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [JP2 M01PTH_2MM](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-4"></a>
### Power and data header · JP3 · 3 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Power and data header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=995e57&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2424](../functional_block_connector_header/example/example_2424/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP3 M03PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1/JP4 share IP+ and JP2/JP5 share IP−. C5 at FILT differs from the VIOUT load on e9043f. R2 and R3 feed U2 −IN. R4/C2 set +IN bias. R1/C1 return VO. C4 and C3 bypass near U1 and U2.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

7 blocks · 40 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP4](oomp_normalized/presentation/functional_blocks.html#B3) | Current path IP+ | Single contact on U1 IP+ pins 1/2, shared by JP1 and JP4. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B4) | Current path IP− | Single contact on U1 IP− pins 3/4, shared by JP2 and JP5. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B5) | Current path IP+ | Single contact on U1 IP+ pins 1/2, shared by JP1 and JP4. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B6) | Current path IP− | Single contact on U1 IP− pins 3/4, shared by JP2 and JP5. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B7) | Amplified current output | Pin 2 is VO at U2 OUT after gain and offset adjustment. Pins 1 and 3 are 5V and GND. |

### Signal connections

Each row follows one net. Length covers all track segments on that net, excluding arcs, zones and via barrels.

| Contact | Signal | Direct contacts | Resistor and capacitor branches | Track mm |
|---|---|---|---|---:|
| JP4.1 | IP+ | JP1.1, U1.1 (IP+), U1.2 (IP+) | — | 10.18 |
| JP5.1 | IP- | JP2.1, U1.3 (IP-), U1.4 (IP-) | — | 10.18 |
| JP1.1 | IP+ | JP4.1, U1.1 (IP+), U1.2 (IP+) | — | 10.18 |
| JP2.1 | IP- | JP5.1, U1.3 (IP-), U1.4 (IP-) | — | 10.18 |
| JP3.2 | VO | U2.1 (OUT) | C1 100pF to Net-(R3-CW), R1 47K to Net-(R3-CW) | 7.24 |
<!-- catalogue-blocks:end -->
