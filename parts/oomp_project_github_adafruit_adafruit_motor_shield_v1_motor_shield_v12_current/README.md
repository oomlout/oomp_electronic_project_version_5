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

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [motor_shield](../../navigation/board_pattern/motor_shield/README.md) / [parallel](../../navigation/board_pattern/motor_shield/parallel/README.md) / [adafruit](../../navigation/board_pattern/motor_shield/parallel/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Motor Shield v1.2 modules">](oomp_normalized/presentation/module_square.svg)

[Indicator](#indicator-blocks) | [Drive](#drive-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Logic](#logic-blocks) | [Power supply](#power-supply-blocks) | [Programming](#programming-blocks)

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0010](../functional_block_indicator_activity/example/example_0010/README.md) | PWR0 LED3MM (unmatched) · R1 1.0K (unmatched) |

### Drive blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · L293D](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [motor](../../navigation/functional_block/drive/motor/README.md) / [l293](../../navigation/functional_block/drive/motor/l293/README.md) / [example_0001](../functional_block_drive_motor_l293/example/example_0001/README.md) | IC1 L293D (unmatched) |
| [B3 · L293D](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [motor](../../navigation/functional_block/drive/motor/README.md) / [l293](../../navigation/functional_block/drive/motor/l293/README.md) / [example_0002](../functional_block_drive_motor_l293/example/example_0002/README.md) | IC2 L293D (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0015](../functional_block_analog_capacitor/example/example_0015/README.md) | C7 100uF/16V (unmatched) |
| [B5 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0016](../functional_block_analog_capacitor/example/example_0016/README.md) | C8 100uF/16V (unmatched) |
| [B6 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0020](../functional_block_analog_rail_bias/example/example_0020/README.md) | R2 10k (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Resistor network](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0009](../functional_block_configuration_resistor_network/example/example_0009/README.md) | RN1 10K-100K (unmatched) |
| [B8 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0006](../functional_block_configuration_strap/example/example_0006/README.md) | PWRJMP0 JP1E (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Arduino](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino](../../navigation/functional_block/connector/arduino/README.md) / [example_0001](../functional_block_connector_arduino/example/example_0001/README.md) | U$1 ARDUINO-NOHOLE (unmatched) |
| [B10 · Arduino](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino](../../navigation/functional_block/connector/arduino/README.md) / [example_0002](../functional_block_connector_arduino/example/example_0002/README.md) | [JP10 PINHD-1X6B](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B11 · Arduino](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino](../../navigation/functional_block/connector/arduino/README.md) / [example_0003](../functional_block_connector_arduino/example/example_0003/README.md) | [JP8 PINHD-1X6B](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B12 · Arduino](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino](../../navigation/functional_block/connector/arduino/README.md) / [example_0004](../functional_block_connector_arduino/example/example_0004/README.md) | [JP5 PINHD-1X6CB](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B13 · Power rails](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0029](../functional_block_connector_header/example/example_0029/README.md) | [JP4 PINHD-1X2](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B14 · Servo signal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0030](../functional_block_connector_header/example/example_0030/README.md) | [SER1 PINHD-1X3](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B15 · Servo signal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0031](../functional_block_connector_header/example/example_0031/README.md) | [SERVO2 PINHD-1X3](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B16 · Power and control](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0032](../functional_block_connector_header/example/example_0032/README.md) | [JP3 PINHD-1X6CB](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B17 · Motor control](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0033](../functional_block_connector_header/example/example_0033/README.md) | [JP1 PINHD-1X8CLEANBIG](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B18 · Motor control](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0034](../functional_block_connector_header/example/example_0034/README.md) | [JP2 PINHD-1X8CLEANBIG](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B19 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0002](../functional_block_connector_terminal/example/example_0002/README.md) | [J3 1X2-3.5MM](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) (candidate) |
| [B20 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0003](../functional_block_connector_terminal/example/example_0003/README.md) | [J1 1X5](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) (candidate) |
| [B21 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0004](../functional_block_connector_terminal/example/example_0004/README.md) | [J2 1X5](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) (candidate) |

### Logic blocks

| Circuit and taxonomy | Components |
|---|---|
| [B22 · 74hc595](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [shift_register](../../navigation/functional_block/logic/shift_register/README.md) / [74hc595](../../navigation/functional_block/logic/shift_register/74hc595/README.md) / [example_0001](../functional_block_logic_shift_register_74hc595/example/example_0001/README.md) | IC3 74HCT595N (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0023](../functional_block_power_supply_bypass/example/example_0023/README.md) | C2 0.1uF (unmatched) |
| [B24 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0024](../functional_block_power_supply_bypass/example/example_0024/README.md) | C4 0.1uF (unmatched) |
| [B25 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0025](../functional_block_power_supply_bypass/example/example_0025/README.md) | C1 100uF/6V (unmatched) |
| [B26 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0026](../functional_block_power_supply_bypass/example/example_0026/README.md) | C3 100uF/6V (unmatched) |
| [B27 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0027](../functional_block_power_supply_bypass/example/example_0027/README.md) | C5 100uF/6V (unmatched) |
| [B28 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0028](../functional_block_power_supply_bypass/example/example_0028/README.md) | C6 C-US025-025X050 (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B29 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=07361c&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0002](../functional_block_programming_reset/example/example_0002/README.md) | RESET0 Reset (unmatched) |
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
