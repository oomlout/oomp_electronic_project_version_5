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

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [motor_shield](../../navigation/board_pattern/motor_shield/README.md) / [parallel](../../navigation/board_pattern/motor_shield/parallel/README.md) / [adafruit](../../navigation/board_pattern/motor_shield/parallel/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Motor Shield v1.1 modules">](oomp_normalized/presentation/module_square.svg)

[Indicator](#indicator-blocks) | [Drive](#drive-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Logic](#logic-blocks) | [Power supply](#power-supply-blocks) | [Programming](#programming-blocks)

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_2f7a11](../../navigation/functional_block/indicator/activity/adafruit/adaf_2f7a11/README.md) | LED1 LED3MM (unmatched) · R1 R-US_0207/10 (unmatched) |

### Drive blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · L293E](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [motor](../../navigation/functional_block/drive/motor/README.md) / [l293](../../navigation/functional_block/drive/motor/l293/README.md) / [adafruit](../../navigation/functional_block/drive/motor/l293/adafruit/README.md) / [adaf_2f7a11](../../navigation/functional_block/drive/motor/l293/adafruit/adaf_2f7a11/README.md) | IC1 L293E (unmatched) |
| [B3 · L293E](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [motor](../../navigation/functional_block/drive/motor/README.md) / [l293](../../navigation/functional_block/drive/motor/l293/README.md) / [adafruit](../../navigation/functional_block/drive/motor/l293/adafruit/README.md) / [adaf_2f7a11_b3](../../navigation/functional_block/drive/motor/l293/adafruit/adaf_2f7a11_b3/README.md) | IC2 L293E (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_2f7a11](../../navigation/functional_block/analog/capacitor/adafruit/adaf_2f7a11/README.md) | C10 0.1uF (unmatched) |
| [B5 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_2f7a11_b5](../../navigation/functional_block/analog/capacitor/adafruit/adaf_2f7a11_b5/README.md) | C11 0.1uF (unmatched) |
| [B6 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_2f7a11_b6](../../navigation/functional_block/analog/capacitor/adafruit/adaf_2f7a11_b6/README.md) | C12 0.1uF (unmatched) |
| [B7 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_2f7a11_b7](../../navigation/functional_block/analog/capacitor/adafruit/adaf_2f7a11_b7/README.md) | C13 0.1uF (unmatched) |
| [B8 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_2f7a11_b8](../../navigation/functional_block/analog/capacitor/adafruit/adaf_2f7a11_b8/README.md) | C20 0.1uF (unmatched) |
| [B9 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_2f7a11_b9](../../navigation/functional_block/analog/capacitor/adafruit/adaf_2f7a11_b9/README.md) | C21 0.1uF (unmatched) |
| [B10 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_2f7a11_b10](../../navigation/functional_block/analog/capacitor/adafruit/adaf_2f7a11_b10/README.md) | C22 0.1uF (unmatched) |
| [B11 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_2f7a11_b11](../../navigation/functional_block/analog/capacitor/adafruit/adaf_2f7a11_b11/README.md) | C23 0.1uF (unmatched) |
| [B12 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_2f7a11_b12](../../navigation/functional_block/analog/capacitor/adafruit/adaf_2f7a11_b12/README.md) | C7 100uF/16V (unmatched) |
| [B13 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_2f7a11_b13](../../navigation/functional_block/analog/capacitor/adafruit/adaf_2f7a11_b13/README.md) | C8 100uF/16V (unmatched) |
| [B14 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_2f7a11](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_2f7a11/README.md) | R2 10k (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Resistor network](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [adafruit](../../navigation/functional_block/configuration/resistor_network/adafruit/README.md) / [adaf_2f7a11](../../navigation/functional_block/configuration/resistor_network/adafruit/adaf_2f7a11/README.md) | RN1 RNX9 (unmatched) |
| [B16 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_2f7a11](../../navigation/functional_block/configuration/strap/adafruit/adaf_2f7a11/README.md) | PWR0 JP1E (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [adafruit](../../navigation/functional_block/connector/contact/adafruit/README.md) / [adaf_2f7a11](../../navigation/functional_block/connector/contact/adafruit/adaf_2f7a11/README.md) | X1 TERM5 (unmatched) |
| [B18 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [adafruit](../../navigation/functional_block/connector/contact/adafruit/README.md) / [adaf_2f7a11_b18](../../navigation/functional_block/connector/contact/adafruit/adaf_2f7a11_b18/README.md) | X2 TERM5 (unmatched) |
| [B19 · Host breakout](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_2f7a11](../../navigation/functional_block/connector/header/adafruit/adaf_2f7a11/README.md) | [JP3 PINHD-1X1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B20 · Servo signal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_2f7a11_b20](../../navigation/functional_block/connector/header/adafruit/adaf_2f7a11_b20/README.md) | [SER1 PINHD-1X3](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B21 · Servo signal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_2f7a11_b21](../../navigation/functional_block/connector/header/adafruit/adaf_2f7a11_b21/README.md) | [SERVO_2 PINHD-1X3](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B22 · Power and control](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_2f7a11_b22](../../navigation/functional_block/connector/header/adafruit/adaf_2f7a11_b22/README.md) | [JP4 PINHD-1X4](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B23 · Power and control](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_2f7a11_b23](../../navigation/functional_block/connector/header/adafruit/adaf_2f7a11_b23/README.md) | [JP1 PINHD-1X6](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B24 · Host breakout](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_2f7a11_b24](../../navigation/functional_block/connector/header/adafruit/adaf_2f7a11_b24/README.md) | [JP2 PINHD-1X6](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B25 · Ground access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_2f7a11_b25](../../navigation/functional_block/connector/header/adafruit/adaf_2f7a11_b25/README.md) | [JP10 PINHD-1X6B](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B26 · Host breakout](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_2f7a11_b26](../../navigation/functional_block/connector/header/adafruit/adaf_2f7a11_b26/README.md) | [JP5 PINHD-1X6B](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B27 · Power rails](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_2f7a11_b27](../../navigation/functional_block/connector/header/adafruit/adaf_2f7a11_b27/README.md) | [JP8 PINHD-1X6B](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B28 · Motor control](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_2f7a11_b28](../../navigation/functional_block/connector/header/adafruit/adaf_2f7a11_b28/README.md) | [J1 PINHD-1X8](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B29 · Motor control](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_2f7a11_b29](../../navigation/functional_block/connector/header/adafruit/adaf_2f7a11_b29/README.md) | [J3 PINHD-1X8](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B30 · Power](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [adafruit](../../navigation/functional_block/connector/power/adafruit/README.md) / [adaf_2f7a11](../../navigation/functional_block/connector/power/adafruit/adaf_2f7a11/README.md) | EXT_PWR0 PINHEAD (unmatched) |

### Logic blocks

| Circuit and taxonomy | Components |
|---|---|
| [B31 · 74hc595](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [shift_register](../../navigation/functional_block/logic/shift_register/README.md) / [74hc595](../../navigation/functional_block/logic/shift_register/74hc595/README.md) / [adafruit](../../navigation/functional_block/logic/shift_register/74hc595/adafruit/README.md) / [adaf_2f7a11](../../navigation/functional_block/logic/shift_register/74hc595/adafruit/adaf_2f7a11/README.md) | IC3 74HCT595N (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B32 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_2f7a11](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_2f7a11/README.md) | C2 0.1uF (unmatched) |
| [B33 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_2f7a11_b33](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_2f7a11_b33/README.md) | C4 0.1uF (unmatched) |
| [B34 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_2f7a11_b34](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_2f7a11_b34/README.md) | C1 100uF/6V (unmatched) |
| [B35 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_2f7a11_b35](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_2f7a11_b35/README.md) | C3 100uF/6V (unmatched) |
| [B36 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_2f7a11_b36](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_2f7a11_b36/README.md) | C5 100uF/6V (unmatched) |
| [B37 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_2f7a11_b37](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_2f7a11_b37/README.md) | C6 C-US025-025X050 (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B38 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f7a11&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [adafruit](../../navigation/functional_block/programming/reset/adafruit/README.md) / [adaf_2f7a11](../../navigation/functional_block/programming/reset/adafruit/adaf_2f7a11/README.md) | RESET0 Reset (unmatched) |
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
