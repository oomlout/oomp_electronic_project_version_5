# AF_mshield-v12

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

OOMP matched **12 of 30 eligible references (40.0%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 36 other references. The PCB contains 33 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| J1, J2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J3, JP4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3, JP5, JP8, JP10 | 4 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| SER1, SERVO2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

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
| IC1 | L293D | DIL16 | No supported OOMP component family could be inferred. |
| IC2 | L293D | DIL16 | No supported OOMP component family could be inferred. |
| IC3 | 74HCT595N | DIL16 | No supported OOMP component family could be inferred. |
| PWR0 | LED3MM | LED3MM | Component family was inferred, but package size was not. |
| PWRJMP0 | JP1E | JP1 | No supported OOMP component family could be inferred. |
| R1 | 1.0K | 0207_10 | Component family was inferred, but package size was not. |
| R2 | 10k | 0207_10 | Component family was inferred, but package size was not. |
| RESET0 | Reset | B3F-10XX | PCB pad count or mounting type conflicts with the inferred part. |
| RN1 | 10K-100K | RN-10 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| U$1 | ARDUINO-NOHOLE | ARDUINO-NOHOLE | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Motor-Shield-v1)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_motor_shield_v1_motor_shield_v12_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [motor_shield](../../navigation/board_pattern/motor_shield/README.md) / [parallel](../../navigation/board_pattern/motor_shield/parallel/README.md) / [example_0001](../board_pattern_motor_shield_parallel/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Motor Shield v1.2 modules">](oomp_normalized/presentation/module_square.svg)

**Still to verify** · Binary Eagle source. Exported schematic and copper only, original terminal groups unverified.

[Activity](#circuit-1) | [Motor](#circuit-2) | [Capacitor](#circuit-3) | [Rail bias](#circuit-4) | [Resistor network](#circuit-5) | [Strap](#circuit-6) | [Arduino shield](#circuit-7) | [Return only header](#circuit-8) | [Power header](#circuit-9) | [Arduino](#circuit-10) | [Power and data header](#circuit-11) | [GPIO header](#circuit-12) | [Terminal](#circuit-13) | [Shift register](#circuit-14) | [VCC rail bypass](#circuit-15) | [Reset](#circuit-16)

<a name="circuit-1"></a>
### Activity · PWR0 · LED3MM

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Activity · PWR0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0010](../functional_block_indicator_activity/example/example_0010/README.md) | PWR0 LED3MM (unmatched) · R1 1.0K (unmatched) |

<a name="circuit-2"></a>
### Motor · 2 × L293D

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Motor · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [motor](../../navigation/functional_block/drive/motor/README.md) / [l293](../../navigation/functional_block/drive/motor/l293/README.md) / [example_0001](../functional_block_drive_motor_l293/example/example_0001/README.md) | IC1 L293D (unmatched) |
| [B3 · Motor · IC2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [motor](../../navigation/functional_block/drive/motor/README.md) / [l293](../../navigation/functional_block/drive/motor/l293/README.md) / [example_0002](../functional_block_drive_motor_l293/example/example_0002/README.md) | IC2 L293D (unmatched) |

<a name="circuit-3"></a>
### Capacitor · 2 × 100uF/16V

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Capacitor · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0015](../functional_block_analog_capacitor/example/example_0015/README.md) | C7 100uF/16V (unmatched) |
| [B5 · Capacitor · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0016](../functional_block_analog_capacitor/example/example_0016/README.md) | C8 100uF/16V (unmatched) |

<a name="circuit-4"></a>
### Rail bias · R2 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Rail bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0020](../functional_block_analog_rail_bias/example/example_0020/README.md) | R2 10k (unmatched) |

<a name="circuit-5"></a>
### Resistor network · RN1 · 10K-100K

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Resistor network · RN1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0009](../functional_block_configuration_resistor_network/example/example_0009/README.md) | RN1 10K-100K (unmatched) |

<a name="circuit-6"></a>
### Strap · PWRJMP0 · JP1E

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Strap · PWRJMP0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0006](../functional_block_configuration_strap/example/example_0006/README.md) | PWRJMP0 JP1E (unmatched) |

<a name="circuit-7"></a>
### Arduino shield · U$1 · 28 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Arduino shield · U$1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino](../../navigation/functional_block/connector/arduino/README.md) / [example_0001](../functional_block_connector_arduino/example/example_0001/README.md)<br>U$1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino_shield](../../navigation/functional_block/connector/arduino_shield/README.md) / [header](../../navigation/functional_block/connector/arduino_shield/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/README.md) / [multi_bank](../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | U$1 ARDUINO-NOHOLE (unmatched) |

<a name="circuit-8"></a>
### Return only header · JP10 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Return only header · JP10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino](../../navigation/functional_block/connector/arduino/README.md) / [example_0002](../functional_block_connector_arduino/example/example_0002/README.md)<br>JP10 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [ground](../../navigation/functional_block/connector/ground/README.md) / [header](../../navigation/functional_block/connector/ground/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/ground/header/2_54_mm/README.md) | [JP10 PINHD-1X6B](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-9"></a>
### Power header · 6 pads · 2.54 mm · 2 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Power header · JP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino](../../navigation/functional_block/connector/arduino/README.md) / [example_0003](../functional_block_connector_arduino/example/example_0003/README.md)<br>JP8 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP8 PINHD-1X6B](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B13 · Power header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0029](../functional_block_connector_header/example/example_0029/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP4 PINHD-1X2](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-10"></a>
### Arduino · JP5 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Arduino · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino](../../navigation/functional_block/connector/arduino/README.md) / [example_0004](../functional_block_connector_arduino/example/example_0004/README.md)<br>JP5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP5 PINHD-1X6CB](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-11"></a>
### Power and data header · 2 × 3 pads · 2.54 mm · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Power and data header · SER1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0030](../functional_block_connector_header/example/example_0030/README.md)<br>SER1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [SER1 PINHD-1X3](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B15 · Power and data header · SERVO2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0031](../functional_block_connector_header/example/example_0031/README.md)<br>SERVO2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [SERVO2 PINHD-1X3](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B16 · Power and data header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0032](../functional_block_connector_header/example/example_0032/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP3 PINHD-1X6CB](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-12"></a>
### GPIO header · 2 × 8 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B17 · GPIO header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0033](../functional_block_connector_header/example/example_0033/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP1 PINHD-1X8CLEANBIG](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B18 · GPIO header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0034](../functional_block_connector_header/example/example_0034/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP2 PINHD-1X8CLEANBIG](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |

<a name="circuit-13"></a>
### Terminal · 2 × 1X5 · 1X2-3.5MM

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Terminal · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0002](../functional_block_connector_terminal/example/example_0002/README.md) | [J3 1X2-3.5MM](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B20 · Terminal · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0003](../functional_block_connector_terminal/example/example_0003/README.md) | [J1 1X5](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |
| [B21 · Terminal · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0004](../functional_block_connector_terminal/example/example_0004/README.md) | [J2 1X5](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |

<a name="circuit-14"></a>
### Shift register · IC3 · 74HCT595N

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Shift register · IC3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [shift_register](../../navigation/functional_block/logic/shift_register/README.md) / [74hc595](../../navigation/functional_block/logic/shift_register/74hc595/README.md) / [example_0001](../functional_block_logic_shift_register_74hc595/example/example_0001/README.md) | IC3 74HCT595N (unmatched) |

<a name="circuit-15"></a>
### VCC rail bypass · 3 × 100uF/6V · 2 × 0.1uF + 1 more

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B23 · VCC rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0023](../functional_block_power_supply_bypass/example/example_0023/README.md) | C2 0.1uF (unmatched) |
| [B24 · VCC rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0024](../functional_block_power_supply_bypass/example/example_0024/README.md) | C4 0.1uF (unmatched) |
| [B25 · VCC rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0025](../functional_block_power_supply_bypass/example/example_0025/README.md) | C1 100uF/6V (unmatched) |
| [B26 · VCC rail bypass · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0026](../functional_block_power_supply_bypass/example/example_0026/README.md) | C3 100uF/6V (unmatched) |
| [B27 · VCC rail bypass · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0027](../functional_block_power_supply_bypass/example/example_0027/README.md) | C5 100uF/6V (unmatched) |
| [B28 · VCC rail bypass · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0028](../functional_block_power_supply_bypass/example/example_0028/README.md) | C6 C-US025-025X050 (unmatched) |

<a name="circuit-16"></a>
### Reset · RESET0 · Reset

| Circuit and taxonomy | Components |
|---|---|
| [B29 · Reset · RESET0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0002](../functional_block_programming_reset/example/example_0002/README.md) | RESET0 Reset (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Binary source. L293D value conflicts with L293E symbol. IC3 distributes direction signals. Verify the 9V link.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

29 blocks · 174 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Binary Eagle source. Exported schematic and copper only, original terminal groups unverified.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U$1](oomp_normalized/presentation/functional_blocks.html#B9) | Arduino motor controls | DIR_CLK, DIR_EN, DIR_LATCH and DIR_SER accompany six PWM lines. Verify D7 and D8. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B10) | Ground access | Shared contacts on GND. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B11) | Power rails | Shared contacts on VCC. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B12) | Host breakout | Six host breakout lines. No analog function established by the labels. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B13) | Power rails | Shared contacts on GND, VCC. |
| [SER1](oomp_normalized/presentation/functional_blocks.html#B14) | Servo signal | PWM1A or PWM1B runs beside VCC and ground. |
| [SERVO2](oomp_normalized/presentation/functional_blocks.html#B15) | Servo signal | PWM1A or PWM1B runs beside VCC and ground. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B16) | Power and control | Host supply row includes 9V, VCC and reset. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B17) | Motor control | Host rows distribute direction register signals and PWM enables. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B18) | Motor control | Host rows distribute direction register signals and PWM enables. |
<!-- catalogue-blocks:end -->
