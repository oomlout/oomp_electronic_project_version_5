# Hardware/LilyPad_Temperature_Sensor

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

OOMP matched **2 of 3 eligible references (66.7%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 7 other references. The PCB contains 9 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U1 | 1 | [`electronic_ic_sensor_analog_temperature_sot_23_microchip_technology_mcp9700t_e_tt`](https://oom.lt/electronic_ic_sensor_analog_temperature_sot_23_microchip_technology_mcp9700t_e_tt) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| TEMP2 | SEWTAP-NOHOLE2 | PETAL-NOHOLE-2SIDE | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/LilyPad_Temperature_Sensor)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=10c6e0) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_lily_pad_temperature_sensor_lily_pad_temperature_sensor_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [temperature](../../navigation/board_pattern/sensor/temperature/README.md) / [contact](../../navigation/board_pattern/sensor/temperature/contact/README.md) / [example_0001](../board_pattern_sensor_temperature_contact/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Lily Pad Temperature Sensor modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0054/README.md) |

[Environmental sensor](#circuit-1) | [Sew tabs](#circuit-2)

<a name="circuit-1"></a>
### Environmental sensor · U1 · MCP9700

The sensor measures environmental conditions and makes the readings available to the host.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Environmental sensor · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=10c6e0&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [environmental](../../navigation/functional_block/sensor/environmental/README.md) / [mcp9700](../../navigation/functional_block/sensor/environmental/mcp9700/README.md) / [example_0001](../functional_block_sensor_environmental_mcp9700/example/example_0001/README.md)<br>↳ Local bypass · C1 0.1uF · VCC to GND | [U1 MCP9700](https://oom.lt/electronic_ic_sensor_analog_temperature_sot_23_microchip_technology_mcp9700t_e_tt) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-2"></a>
### Sew tabs · TEMP+0 · SEWTAP6

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Sew tabs · TEMP+0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=10c6e0&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [sew_tab](../../navigation/functional_block/connector/sew_tab/README.md) / [example_0028](../functional_block_connector_sew_tab/example/example_0028/README.md) | TEMP+0 SEWTAP6 (unmatched) · TEMP-0 SEWTAP6 (unmatched) · TEMPS0 SEWTAP6 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

MCP9700 pin 2 reaches TEMPS0. TEMP+0 and TEMP-0 carry VCC and GND to pins 1 and 3. Aliases preserve all three original sew tabs.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

2 blocks · 8 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
