# AF_mshield-v11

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

OOMP matched **11 of 39 eligible references (28.2%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 40 other references. The PCB contains 41 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| J1, J3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP2, JP5, JP8, JP10 | 5 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| SER1, SERVO_2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 100uF/6V | E2,5-5 | Component family was inferred, but package size was not. |
| C2 | 0.1uF | C025-025X050 | Component family was inferred, but package size was not. |
| C3 | 100uF/6V | E2,5-5 | Component family was inferred, but package size was not. |
| C4 | 0.1uF | C025-025X050 | Component family was inferred, but package size was not. |
| C5 | 100uF/6V | E2,5-5 | Component family was inferred, but package size was not. |
| C6 | C-US025-025X050 | C025-025X050 | Component family was inferred, but package size was not. |
| C7 | 100uF/16V | E2,5-6 | Component family was inferred, but package size was not. |
| C8 | 100uF/16V | E2,5-6 | Component family was inferred, but package size was not. |
| C10 | 0.1uF | C025-025X050 | Component family was inferred, but package size was not. |
| C11 | 0.1uF | C025-025X050 | Component family was inferred, but package size was not. |
| C12 | 0.1uF | C025-025X050 | Component family was inferred, but package size was not. |
| C13 | 0.1uF | C025-025X050 | Component family was inferred, but package size was not. |
| C20 | 0.1uF | C025-025X050 | Component family was inferred, but package size was not. |
| C21 | 0.1uF | C025-025X050 | Component family was inferred, but package size was not. |
| C22 | 0.1uF | C025-025X050 | Component family was inferred, but package size was not. |
| C23 | 0.1uF | C025-025X050 | Component family was inferred, but package size was not. |
| EXT_PWR0 | PINHEAD | TERMBLOCK508 | Component family was inferred, but package size was not. |
| IC1 | L293E | DIL16 | No supported OOMP component family could be inferred. |
| IC2 | L293E | DIL16 | No supported OOMP component family could be inferred. |
| IC3 | 74HCT595N | DIL16 | No supported OOMP component family could be inferred. |
| LED1 | LED3MM | LED3MM | Component family was inferred, but package size was not. |
| PWR0 | JP1E | JP1 | No supported OOMP component family could be inferred. |
| R1 | R-US_0207/10 | 0207_10 | Component family was inferred, but package size was not. |
| R2 | 10k | 0207_10 | Component family was inferred, but package size was not. |
| RESET0 | Reset | B3F-10XX | PCB pad count or mounting type conflicts with the inferred part. |
| RN1 | RNX9 | RN-10 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| X1 | TERM5 | TERM1X5 | No supported OOMP component family could be inferred. |
| X2 | TERM5 | TERM1X5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Motor-Shield-v1)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_motor_shield_v1_motor_shield_v11_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [motor_shield](../../navigation/board_pattern/motor_shield/README.md) / [parallel](../../navigation/board_pattern/motor_shield/parallel/README.md) / [example_0002](../board_pattern_motor_shield_parallel/example/example_0002/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Motor Shield v1.1 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0144/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0169/README.md) |

**Still to verify** · Binary Eagle source. Exported schematic and copper only, original terminal groups unverified.

[Activity](#circuit-1) | [Motor](#circuit-2) | [Capacitor](#circuit-3) | [Rail bias](#circuit-4) | [Resistor network](#circuit-5) | [Strap](#circuit-6) | [Contact](#circuit-7) | [Host breakout header](#circuit-8) | [Power and data header](#circuit-9) | [Power header](#circuit-10) | [Host breakout header](#circuit-11) | [Return only header](#circuit-12) | [GPIO header](#circuit-13) | [Power](#circuit-14) | [Shift register](#circuit-15) | [VCC rail bypass](#circuit-16) | [Reset](#circuit-17)

<a name="circuit-1"></a>
### Activity · LED1 · LED3MM

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Activity · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0066](../functional_block_indicator_activity/example/example_0066/README.md) | LED1 LED3MM (unmatched) · R1 R-US_0207/10 (unmatched) |

<a name="circuit-2"></a>
### Motor · 2 × L293E

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Motor · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [motor](../../navigation/functional_block/drive/motor/README.md) / [l293](../../navigation/functional_block/drive/motor/l293/README.md) / [example_0003](../functional_block_drive_motor_l293/example/example_0003/README.md) | IC1 L293E (unmatched) |
| [B3 · Motor · IC2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [motor](../../navigation/functional_block/drive/motor/README.md) / [l293](../../navigation/functional_block/drive/motor/l293/README.md) / [example_0004](../functional_block_drive_motor_l293/example/example_0004/README.md) | IC2 L293E (unmatched) |

<a name="circuit-3"></a>
### Capacitor · 8 × 0.1uF · 2 × 100uF/16V

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Capacitor · C10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0076](../functional_block_analog_capacitor/example/example_0076/README.md) | C10 0.1uF (unmatched) |
| [B5 · Capacitor · C11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0081](../functional_block_analog_capacitor/example/example_0081/README.md) | C11 0.1uF (unmatched) |
| [B6 · Capacitor · C12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0082](../functional_block_analog_capacitor/example/example_0082/README.md) | C12 0.1uF (unmatched) |
| [B7 · Capacitor · C13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0083](../functional_block_analog_capacitor/example/example_0083/README.md) | C13 0.1uF (unmatched) |
| [B8 · Capacitor · C20](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0084](../functional_block_analog_capacitor/example/example_0084/README.md) | C20 0.1uF (unmatched) |
| [B9 · Capacitor · C21](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0085](../functional_block_analog_capacitor/example/example_0085/README.md) | C21 0.1uF (unmatched) |
| [B10 · Capacitor · C22](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0077](../functional_block_analog_capacitor/example/example_0077/README.md) | C22 0.1uF (unmatched) |
| [B11 · Capacitor · C23](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0078](../functional_block_analog_capacitor/example/example_0078/README.md) | C23 0.1uF (unmatched) |
| [B12 · Capacitor · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0079](../functional_block_analog_capacitor/example/example_0079/README.md) | C7 100uF/16V (unmatched) |
| [B13 · Capacitor · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0080](../functional_block_analog_capacitor/example/example_0080/README.md) | C8 100uF/16V (unmatched) |

<a name="circuit-4"></a>
### Rail bias · R2 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Rail bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0136](../functional_block_analog_rail_bias/example/example_0136/README.md) | R2 10k (unmatched) |

<a name="circuit-5"></a>
### Resistor network · RN1 · RNX9

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Resistor network · RN1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0064](../functional_block_configuration_resistor_network/example/example_0064/README.md) | RN1 RNX9 (unmatched) |

<a name="circuit-6"></a>
### Strap · PWR0 · JP1E

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Strap · PWR0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0062](../functional_block_configuration_strap/example/example_0062/README.md) | PWR0 JP1E (unmatched) |

<a name="circuit-7"></a>
### Contact · 2 × TERM5

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Contact · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0016](../functional_block_connector_contact/example/example_0016/README.md) | X1 TERM5 (unmatched) |
| [B18 · Contact · X2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0017](../functional_block_connector_contact/example/example_0017/README.md) | X2 TERM5 (unmatched) |

<a name="circuit-8"></a>
### Host breakout header · JP3 · 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Host breakout header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0247](../functional_block_connector_header/example/example_0247/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) | [JP3 PINHD-1X1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-9"></a>
### Power and data header · 2 × 3 pads · 2.54 mm · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Power and data header · SER1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0248](../functional_block_connector_header/example/example_0248/README.md)<br>SER1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [SER1 PINHD-1X3](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B21 · Power and data header · SERVO_2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0249](../functional_block_connector_header/example/example_0249/README.md)<br>SERVO_2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [SERVO_2 PINHD-1X3](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B23 · Power and data header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0251](../functional_block_connector_header/example/example_0251/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP1 PINHD-1X6](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-10"></a>
### Power header · 4 pads · 2.54 mm · 6 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Power header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0250](../functional_block_connector_header/example/example_0250/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP4 PINHD-1X4](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B27 · Power header · JP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0255](../functional_block_connector_header/example/example_0255/README.md)<br>JP8 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP8 PINHD-1X6B](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-11"></a>
### Host breakout header · 2 × 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Host breakout header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0252](../functional_block_connector_header/example/example_0252/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP2 PINHD-1X6](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B26 · Host breakout header · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0254](../functional_block_connector_header/example/example_0254/README.md)<br>JP5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP5 PINHD-1X6B](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-12"></a>
### Return only header · JP10 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B25 · Return only header · JP10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0253](../functional_block_connector_header/example/example_0253/README.md)<br>JP10 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [ground](../../navigation/functional_block/connector/ground/README.md) / [header](../../navigation/functional_block/connector/ground/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/ground/header/2_54_mm/README.md) | [JP10 PINHD-1X6B](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-13"></a>
### GPIO header · 2 × 8 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B28 · GPIO header · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0256](../functional_block_connector_header/example/example_0256/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [J1 PINHD-1X8](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B29 · GPIO header · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0257](../functional_block_connector_header/example/example_0257/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [J3 PINHD-1X8](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |

<a name="circuit-14"></a>
### Power · EXT_PWR0 · PINHEAD

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B30 · Power · EXT_PWR0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [example_0005](../functional_block_connector_power/example/example_0005/README.md) | EXT_PWR0 PINHEAD (unmatched) |

<a name="circuit-15"></a>
### Shift register · IC3 · 74HCT595N

| Circuit and taxonomy | Components |
|---|---|
| [B31 · Shift register · IC3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [shift_register](../../navigation/functional_block/logic/shift_register/README.md) / [74hc595](../../navigation/functional_block/logic/shift_register/74hc595/README.md) / [example_0002](../functional_block_logic_shift_register_74hc595/example/example_0002/README.md) | IC3 74HCT595N (unmatched) |

<a name="circuit-16"></a>
### VCC rail bypass · 3 × 100uF/6V · 2 × 0.1uF + 1 more

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B32 · VCC rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0248](../functional_block_power_supply_bypass/example/example_0248/README.md) | C2 0.1uF (unmatched) |
| [B33 · VCC rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0249](../functional_block_power_supply_bypass/example/example_0249/README.md) | C4 0.1uF (unmatched) |
| [B34 · VCC rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0250](../functional_block_power_supply_bypass/example/example_0250/README.md) | C1 100uF/6V (unmatched) |
| [B35 · VCC rail bypass · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0251](../functional_block_power_supply_bypass/example/example_0251/README.md) | C3 100uF/6V (unmatched) |
| [B36 · VCC rail bypass · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0252](../functional_block_power_supply_bypass/example/example_0252/README.md) | C5 100uF/6V (unmatched) |
| [B37 · VCC rail bypass · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0253](../functional_block_power_supply_bypass/example/example_0253/README.md) | C6 C-US025-025X050 (unmatched) |

<a name="circuit-17"></a>
### Reset · RESET0 · Reset

| Circuit and taxonomy | Components |
|---|---|
| [B38 · Reset · RESET0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0017](../functional_block_programming_reset/example/example_0017/README.md) | RESET0 Reset (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Binary source. IC3 distributes direction signals to IC1 and IC2. Check the 9V to V+ link. L293E labels and output capacitors.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

38 blocks · 171 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Binary Eagle source. Exported schematic and copper only, original terminal groups unverified.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B19) | Host breakout | Single host contact shared with J1. |
| [SER1](oomp_normalized/presentation/functional_blocks.html#B20) | Servo signal | PWM1A or PWM1B runs beside VCC and ground. |
| [SERVO_2](oomp_normalized/presentation/functional_blocks.html#B21) | Servo signal | PWM1A or PWM1B runs beside VCC and ground. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B22) | Power and control | Host rails include 9V, ground and VCC. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B23) | Power and control | Host rails include 9V, ground and VCC. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B24) | Host breakout | Six host breakout lines. No analog function established by the labels. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B25) | Ground access | Shared contacts on GND. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B26) | Host breakout | Six host breakout lines. No analog function established by the labels. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B27) | Power rails | Shared contacts on VCC. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B28) | Motor control | Host rows distribute direction register signals and PWM enables. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B29) | Motor control | Host rows distribute direction register signals and PWM enables. |
<!-- catalogue-blocks:end -->
