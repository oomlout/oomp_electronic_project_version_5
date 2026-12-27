# Adafruit AT42QT1070 Breakout

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_standalone_capacitive_sensor_pcb_adafruit_at42_qt1070_breakout_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_standalone_capacitive_sensor_pcb_adafruit_at42_qt1070_breakout_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| KiCad populated view | Isometric view |
| :---: | :---: |
| [![KiCad populated view](oomp_normalized/presentation/previews/pcb_3d_populated.webp)](oomp_normalized/presentation/images/pcb_3d_populated.png) | [![Isometric view](oomp_normalized/presentation/previews/pcb_isometric.webp)](oomp_normalized/presentation/images/pcb_isometric.png) |

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **22 of 23 eligible references (95.7%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 11 other references. The PCB contains 26 footprints. The last render placed 13 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED1, LED2, LED3, LED4, LED5 | 5 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1, R2, R3, R4, R5 | 5 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R6, R7, R8, R9, R10 | 5 | [`electronic_resistor_0805_470_ohm`](https://oom.lt/electronic_resistor_0805_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$1, U$2, U$3, U$4 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC1 | AT42QT1070-SSU | SO14 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **32 DRC violations** (16 errors and 16 warnings) and **0 unconnected items**. 6 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-Standalone-Capacitive-Sensor-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=05aa0a) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_standalone_capacitive_sensor_pcb_adafruit_at42_qt1070_breakout_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [input](../../navigation/board_pattern/input/README.md) / [adafruit](../../navigation/board_pattern/input/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit AT42 QT1070 Breakout modules">](oomp_normalized/presentation/module_square.svg)

[Input](#input-blocks) | [Indicator](#indicator-blocks) | [Connector](#connector-blocks)

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Touch channels](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=05aa0a&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [touch](../../navigation/functional_block/input/touch/README.md) / [at42qt1070](../../navigation/functional_block/input/touch/at42qt1070/README.md) / [adafruit](../../navigation/functional_block/input/touch/at42qt1070/adafruit/README.md) / [adaf_05aa0a](../../navigation/functional_block/input/touch/at42qt1070/adafruit/adaf_05aa0a/README.md) | IC1 AT42QT1070-SSU (unmatched) · [R1 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) · [R2 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) · [R3 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) · [R4 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) · [R5 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=05aa0a&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_05aa0a](../../navigation/functional_block/indicator/activity/adafruit/adaf_05aa0a/README.md) | [LED1 LEDCHIP-LED0805](https://oom.lt/electronic_led_0805) · [R6 470](https://oom.lt/electronic_resistor_0805_470_ohm) |
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=05aa0a&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_05aa0a_b3](../../navigation/functional_block/indicator/activity/adafruit/adaf_05aa0a_b3/README.md) | [LED2 LEDCHIP-LED0805](https://oom.lt/electronic_led_0805) · [R7 470](https://oom.lt/electronic_resistor_0805_470_ohm) |
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=05aa0a&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_05aa0a_b4](../../navigation/functional_block/indicator/activity/adafruit/adaf_05aa0a_b4/README.md) | [LED3 LEDCHIP-LED0805](https://oom.lt/electronic_led_0805) · [R8 470](https://oom.lt/electronic_resistor_0805_470_ohm) |
| [B5 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=05aa0a&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_05aa0a_b5](../../navigation/functional_block/indicator/activity/adafruit/adaf_05aa0a_b5/README.md) | [LED4 LEDCHIP-LED0805](https://oom.lt/electronic_led_0805) · [R9 470](https://oom.lt/electronic_resistor_0805_470_ohm) |
| [B6 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=05aa0a&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_05aa0a_b6](../../navigation/functional_block/indicator/activity/adafruit/adaf_05aa0a_b6/README.md) | [LED5 LEDCHIP-LED0805](https://oom.lt/electronic_led_0805) · [R10 470](https://oom.lt/electronic_resistor_0805_470_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Touch status outputs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=05aa0a&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_05aa0a](../../navigation/functional_block/connector/header/adafruit/adaf_05aa0a/README.md) | [JP1 PINHD-1X6CB](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B8 · Touch electrode inputs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=05aa0a&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_05aa0a_b8](../../navigation/functional_block/connector/header/adafruit/adaf_05aa0a_b8/README.md) | [JP3 PINHD-1X6CB](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Standalone mode with IC1 MODE and reset tied to VDD. Each of five inputs has its own 10 kΩ series resistor. GO and OUT1–4 each share a cathode with a separate 470 Ω LED branch.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

8 blocks · 58 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B7) | Touch status outputs | Pin 1 carries VDD. Pins 2–6 expose GO and OUT1–4 at IC1 and LED1–5 cathodes. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B8) | Touch electrode inputs | Pins 1–5 run through R5–R1 to IC1 IN4, IN3, IN2, IN1 and G_IN. Pin 6 is GND. |

### Signal connections

Each row follows one net. Length covers all track segments on that net, excluding arcs, zones and via barrels.

| Contact | Signal | Direct contacts | Resistor and capacitor branches | Track mm |
|---|---|---|---|---:|
| JP1.2 | GO | IC1.3 (G_OUT), LED1.C | — | 18.14 |
| JP1.3 | OUT1 | IC1.8 (OUT1), LED2.C | — | 20.58 |
| JP1.4 | OUT2 | IC1.7 (OUT2), LED3.C | — | 16.30 |
| JP1.5 | OUT3 | IC1.6 (OUT3), LED4.C | — | 8.70 |
| JP1.6 | OUT4 | IC1.5 (OUT4), LED5.C | — | 19.39 |
| JP3.1 | Net-(JP3-Pad1) | — | R5 10K to Net-(IC1-IN4) | 2.48 |
| JP3.2 | Net-(JP3-Pad2) | — | R4 10K to Net-(IC1-IN3) | 2.53 |
| JP3.3 | Net-(JP3-Pad3) | — | R3 10K to Net-(IC1-IN2) | 2.48 |
| JP3.4 | Net-(JP3-Pad4) | — | R2 10K to Net-(IC1-IN1) | 2.48 |
| JP3.5 | Net-(JP3-Pad5) | — | R1 10K to Net-(IC1-G_IN) | 2.48 |
<!-- catalogue-blocks:end -->
