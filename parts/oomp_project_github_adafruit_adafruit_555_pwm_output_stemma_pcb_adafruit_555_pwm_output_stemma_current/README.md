# Adafruit 555 PWM Output STEMMA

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

OOMP matched **14 of 21 eligible references (66.7%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 44 other references. The PCB contains 43 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C5 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4 | 2 | [`electronic_capacitor_0603_10_nano_farad`](https://oom.lt/electronic_capacitor_0603_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_33000_ohm`](https://oom.lt/electronic_resistor_0603_33000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0603_1000000_ohm`](https://oom.lt/electronic_resistor_0603_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$1, U$8 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC1 | TLC555 | SO08 | No supported OOMP component family could be inferred. |
| R2 | 3314J-1-503E 50K | RTRIM3314J | PCB pad count or mounting type conflicts with the inferred part. |
| R5 | 2.8K | 0603-NO | The exact normalized component is not present in the OOMP parts directory. |
| SW1 | SLIDE_SWITCH | SPDT_SMT_SSSS811101 | No supported OOMP component family could be inferred. |
| U1 | 74HC1G04 | SC70-5 | No supported OOMP component family could be inferred. |
| U2 | MIC5225-5.0 | SOT23-5 | No supported OOMP component family could be inferred. |
| X4 | JST PH 3 | JSTPH3 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-555-PWM-Output-STEMMA-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a99137) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_555_pwm_output_stemma_pcb_adafruit_555_pwm_output_stemma_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [clock](../../navigation/board_pattern/clock/README.md) / [timer](../../navigation/board_pattern/clock/timer/README.md) / [adafruit](../../navigation/board_pattern/clock/timer/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit 555 PWM Output STEMMA modules">](oomp_normalized/presentation/module_square.svg)

[Clock](#clock-blocks) | [Indicator](#indicator-blocks) | [Power supply](#power-supply-blocks) | [Connector](#connector-blocks) | [Logic](#logic-blocks)

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · PWM timer](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a99137&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [timer](../../navigation/functional_block/clock/timer/README.md) / [tlc555](../../navigation/functional_block/clock/timer/tlc555/README.md) / [adafruit](../../navigation/functional_block/clock/timer/tlc555/adafruit/README.md) / [adaf_a99137](../../navigation/functional_block/clock/timer/tlc555/adafruit/adaf_a99137/README.md) | IC1 TLC555 (unmatched) · [C3 10 nF](https://oom.lt/electronic_capacitor_0603_10_nano_farad) · SW1 SLIDE_SWITCH (unmatched) · R2 3314J-1-503E 50K (unmatched) · [R4 1Mohm](https://oom.lt/electronic_resistor_0603_1000000_ohm) · [R5 2.8K](https://oom.lt/electronic_resistor_0603_2800_ohm) (candidate) · [C2 1 uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C4 10 nF](https://oom.lt/electronic_capacitor_0603_10_nano_farad) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a99137&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [adafruit](../../navigation/functional_block/indicator/status/power/adafruit/README.md) / [adaf_a99137](../../navigation/functional_block/indicator/status/power/adafruit/adaf_a99137/README.md) | [D2 GREEN](https://oom.lt/electronic_led_0603_green) · [R3 33K](https://oom.lt/electronic_resistor_0603_33000_ohm) · SJ1 SOLDERJUMPER_CLOSED (unmatched) |
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a99137&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_8776b1](../../navigation/functional_block/indicator/activity/adafruit/adaf_8776b1/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · SJ2 SOLDERJUMPER_CLOSED (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · MIC5225-5.0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a99137&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5225](../../navigation/functional_block/power_supply/linear_regulator/mic5225/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/mic5225/adafruit/README.md) / [adaf_a99137](../../navigation/functional_block/power_supply/linear_regulator/mic5225/adafruit/adaf_a99137/README.md) | U2 MIC5225-5.0 (unmatched) · [C5 1 uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B9 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a99137&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_f1f7d9_b18_revision_2](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_f1f7d9_b18_revision_2/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · PWM output](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a99137&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_8776b1](../../navigation/functional_block/connector/header/adafruit/adaf_8776b1/README.md) | [JP1 0.1" Header](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B6 · PWM output](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a99137&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_b08476](../../navigation/functional_block/connector/header/adafruit/adaf_b08476/README.md) | [JP2 0.1" Header](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B7 · Jst](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a99137&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [adafruit](../../navigation/functional_block/connector/jst/adafruit/README.md) / [adaf_7e0ec4](../../navigation/functional_block/connector/jst/adafruit/adaf_7e0ec4/README.md) | X4 JST PH 3 (unmatched) |

### Logic blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · 74hc1g04](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a99137&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [inverter](../../navigation/functional_block/logic/inverter/README.md) / [74hc1g04](../../navigation/functional_block/logic/inverter/74hc1g04/README.md) / [adafruit](../../navigation/functional_block/logic/inverter/74hc1g04/adafruit/README.md) / [adaf_a99137](../../navigation/functional_block/logic/inverter/74hc1g04/adafruit/adaf_a99137/README.md) | U1 74HC1G04 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

SW1 selects C2 or C4 on THR. R2 and R5 feed back Q. U1 is labelled 74HC1G04. SJ2 selects the output LED.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

9 blocks · 61 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B5) | PWM output | Pin 1 takes SIGNAL from U1 after inversion. Pins 2 and 3 supply VIN and GND. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B6) | PWM output | Pin 1 takes SIGNAL from U1 after inversion. Pins 2 and 3 supply VIN and GND. |
<!-- catalogue-blocks:end -->
