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

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor_breakout](../../navigation/board_pattern/sensor_breakout/README.md) / [sparkfun](../../navigation/board_pattern/sensor_breakout/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="ACS723 Low Current Sensor modules">](oomp_normalized/presentation/module_square.svg)

[Sensor](#sensor-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks)

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Current sensor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e9043f&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [current](../../navigation/functional_block/sensor/current/README.md) / [acs723](../../navigation/functional_block/sensor/current/acs723/README.md) / [sparkfun](../../navigation/functional_block/sensor/current/acs723/sparkfun/README.md) / [spar_e9043f](../../navigation/functional_block/sensor/current/acs723/sparkfun/spar_e9043f/README.md) | U1 ACS723 (unmatched) · [C5 1nF](https://oom.lt/electronic_capacitor_0603_1_nano_farad) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Gain and offset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e9043f&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [amplifier](../../navigation/functional_block/analog/amplifier/README.md) / [opa344](../../navigation/functional_block/analog/amplifier/opa344/README.md) / [sparkfun](../../navigation/functional_block/analog/amplifier/opa344/sparkfun/README.md) / [spar_e9043f](../../navigation/functional_block/analog/amplifier/opa344/sparkfun/spar_e9043f/README.md) | [U2 OPA344](https://oom.lt/electronic_ic_amplifier_operational_amplifier_sot_23_5_texas_instruments_opa344) · [R2 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · VR1 10k (unmatched) · [R1 22k](https://oom.lt/electronic_resistor_0603_22000_ohm) · [C1 100pF](https://oom.lt/electronic_capacitor_0603_100_pico_farad) · VR2 10k (unmatched) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Bandwidth](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e9043f&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [mode](../../navigation/functional_block/configuration/mode/README.md) / [sparkfun](../../navigation/functional_block/configuration/mode/sparkfun/README.md) / [spar_e9043f](../../navigation/functional_block/configuration/mode/sparkfun/spar_e9043f/README.md) | JP1 JUMPER-SMT_2_NO_SILK (unmatched) · [R5 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Electrical standoff](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e9043f&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [electrical_standoff](../../navigation/functional_block/connector/electrical_standoff/README.md) / [sparkfun](../../navigation/functional_block/connector/electrical_standoff/sparkfun/README.md) / [spar_e9043f](../../navigation/functional_block/connector/electrical_standoff/sparkfun/spar_e9043f/README.md) | J1 CONN_01SMTSO-256-ET-0.165DIA (unmatched) |
| [B5 · Electrical standoff](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e9043f&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [electrical_standoff](../../navigation/functional_block/connector/electrical_standoff/README.md) / [sparkfun](../../navigation/functional_block/connector/electrical_standoff/sparkfun/README.md) / [spar_e9043f_b5](../../navigation/functional_block/connector/electrical_standoff/sparkfun/spar_e9043f_b5/README.md) | J2 CONN_01SMTSO-256-ET-0.165DIA (unmatched) |
| [B6 · Current path](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e9043f&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_e9043f](../../navigation/functional_block/connector/header/sparkfun/spar_e9043f/README.md) | [J3 CONN_021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B7 · Amplified current output](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e9043f&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_e9043f_b7](../../navigation/functional_block/connector/header/sparkfun/spar_e9043f_b7/README.md) | [JP3 M03PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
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
