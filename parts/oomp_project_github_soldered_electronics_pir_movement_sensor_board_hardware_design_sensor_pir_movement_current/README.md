# CAD/V2.2.0/PIR Movement sensor board

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_soldered_electronics_pir_movement_sensor_board_hardware_design_sensor_pir_movement_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **16 of 18 eligible references (88.9%)**. Those matches cover 14 distinct catalogue entries. The matcher excluded 34 other references. The PCB contains 43 footprints. The last render placed 10 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C4 | 1 | [`electronic_capacitor_0603_10_nano_farad`](https://oom.lt/electronic_capacitor_0603_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C5 | 1 | [`electronic_capacitor_8_mm_diameter_14_5_mm_tall_electrolytic_680_micro_farad_16_volt`](https://oom.lt/electronic_capacitor_8_mm_diameter_14_5_mm_tall_electrolytic_680_micro_farad_16_volt) | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| H1, H2 | 2 | [`mechanical_mounting_hole_3_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| K1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| Q1 | 1 | [`electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode`](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode) | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| Q2 | 1 | [`electronic_transistor_sot_23_bipolar_pnp`](https://oom.lt/electronic_transistor_sot_23_bipolar_pnp) | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| R2 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4 | 1 | [`electronic_resistor_0603_10_ohm`](https://oom.lt/electronic_resistor_0603_10_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U1 | 1 | [`electronic_sensor_pir_3_pin_am312`](https://oom.lt/electronic_sensor_pir_3_pin_am312) | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| U2 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_sot_23_5_se5218`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_se5218) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U3 | 1 | [`electronic_ic_timer_555_timer_soic_8_texas_instruments_ne555dr`](https://oom.lt/electronic_ic_timer_555_timer_soic_8_texas_instruments_ne555dr) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| K2 | PIR_lens | e-radionica.com footprinti:PIR_senzor_kapica | No supported OOMP component family could be inferred. |
| R1 | TC33X-2-105E | e-radionica.com footprinti:tc33x-2-103e | PCB pad count or mounting type conflicts with the inferred part. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/SolderedElectronics/PIR-Movement-sensor-board-hardware-design)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69b36d) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_soldered_electronics_pir_movement_sensor_board_hardware_design_sensor_pir_movement_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor_breakout](../../navigation/board_pattern/sensor_breakout/README.md) / [soldered_electronics](../../navigation/board_pattern/sensor_breakout/soldered_electronics/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="PIR Movement Sensor modules">](oomp_normalized/presentation/module_square.svg)

[Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Clock](#clock-blocks) | [Sensor](#sensor-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks)

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · PIR supply](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69b36d&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [se5218](../../navigation/functional_block/power_supply/linear_regulator/se5218/README.md) / [soldered_electronics](../../navigation/functional_block/power_supply/linear_regulator/se5218/soldered_electronics/README.md) / [sold_69b36d](../../navigation/functional_block/power_supply/linear_regulator/se5218/soldered_electronics/sold_69b36d/README.md) | [U2 SE5218](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_se5218) · [C1 2u2](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) · [C2 2u2](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) · JP1 SMD-JUMPER-CONNECTED_TRACE_SLODERMASK (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Trigger stage](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69b36d&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [soldered_electronics](../../navigation/functional_block/analog/transistor/soldered_electronics/README.md) / [sold_69b36d](../../navigation/functional_block/analog/transistor/soldered_electronics/sold_69b36d/README.md) | [Q1 NMOS](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode) · [R2 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [Q2 PNP](https://oom.lt/electronic_transistor_sot_23_bipolar_pnp) · [R4 10R](https://oom.lt/electronic_resistor_0603_10_ohm) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Delay circuit](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69b36d&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [timer](../../navigation/functional_block/clock/timer/README.md) / [ne555](../../navigation/functional_block/clock/timer/ne555/README.md) / [soldered_electronics](../../navigation/functional_block/clock/timer/ne555/soldered_electronics/README.md) / [sold_69b36d](../../navigation/functional_block/clock/timer/ne555/soldered_electronics/sold_69b36d/README.md) | [U3 NE555DR](https://oom.lt/electronic_ic_timer_555_timer_soic_8_texas_instruments_ne555dr) · R1 TC33X-2-105E (unmatched) · [R3 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · [C5 EMZR160ARA681MHA0G](https://oom.lt/electronic_capacitor_8_mm_diameter_14_5_mm_tall_electrolytic_680_micro_farad_16_volt) · [C4 10n](https://oom.lt/electronic_capacitor_0603_10_nano_farad) · [C3 100n](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · AM312](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69b36d&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [motion](../../navigation/functional_block/sensor/motion/README.md) / [am312](../../navigation/functional_block/sensor/motion/am312/README.md) / [soldered_electronics](../../navigation/functional_block/sensor/motion/am312/soldered_electronics/README.md) / [sold_c34e50_b4](../../navigation/functional_block/sensor/motion/am312/soldered_electronics/sold_c34e50_b4/README.md) | [U1 AM312](https://oom.lt/electronic_sensor_pir_3_pin_am312) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69b36d&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [soldered_electronics](../../navigation/functional_block/configuration/strap/soldered_electronics/README.md) / [sold_8babd4_b12](../../navigation/functional_block/configuration/strap/soldered_electronics/sold_8babd4_b12/README.md) | JP2 SMD_JUMPER (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · PIR direct and timed outputs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69b36d&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [soldered_electronics](../../navigation/functional_block/connector/header/soldered_electronics/README.md) / [sold_69b36d](../../navigation/functional_block/connector/header/soldered_electronics/sold_69b36d/README.md) | [K1 HEADER_MALE_4X1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

AM312 REL reaches Q1 gate. The NE555 OUT is separate. JP1 links 5V to U2 VIN and EN. JP2 spans 5V and 3V3. Q2 is drawn as PNP with emitter grounded. Confirm polarity, R1 value versus footprint and link states. K2 is a pinless PIR lens.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

6 blocks · 49 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [K1](oomp_normalized/presentation/functional_blocks.html#B6) | PIR direct and timed outputs | REL taps the AM312 and Q1 gate. OUT taps the NE555 delay circuit. Pins 1 and 4 carry GND and 5V. |

### Signal connections

Each row follows one net. Length covers all track segments on that net, excluding arcs, zones and via barrels.

| Contact | Signal | Direct contacts | Resistor and capacitor branches | Track mm |
|---|---|---|---|---:|
| K1.3 | OUT | U3.3 (OUT) | — | 13.54 |
| K1.2 | REL | Q1.1 (G), U1.2 (REL) | — | 25.05 |

K2 · Pinless PIR lens. Four unnumbered through holes without assigned nets.
<!-- catalogue-blocks:end -->
