# Hardware/SparkFun_MIDI_Shield

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_midi_shield_spark_fun_midi_shield_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **10 of 25 eligible references (40.0%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 28 other references. The PCB contains 36 footprints. The last render placed 8 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| LED1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED2 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2, R3, R4 | 4 | [`electronic_resistor_0603_220_ohm`](https://oom.lt/electronic_resistor_0603_220_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5, R6 | 2 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| RV1, RV2 | 2 | [`mechanical_mounting_hole_1_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_1_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | MBRA140 | SMA-DIODE | Component family was inferred, but package size was not. |
| J1 | MIDI IN | 5-PIN-DIN-RA-PCB-NEW | No supported OOMP component family could be inferred. |
| J2 | MIDI OUT | 5-PIN-DIN-RA-PCB-NEW | No supported OOMP component family could be inferred. |
| J3 | UNO_R3_SHIELD | UNO_R3_SHIELD | No supported OOMP component family could be inferred. |
| S1 | Reset | TACTILE-SWITCH-SMD | No supported OOMP component family could be inferred. |
| S2 | RUN/PROGRAM | AYZ0202 | No supported OOMP component family could be inferred. |
| S3 | SWITCH-MOMENTARY-212MM | TACTILE-PTH-12MM | No supported OOMP component family could be inferred. |
| S4 | SWITCH-MOMENTARY-212MM | TACTILE-PTH-12MM | No supported OOMP component family could be inferred. |
| S5 | SWITCH-MOMENTARY-212MM | TACTILE-PTH-12MM | No supported OOMP component family could be inferred. |
| SJ4 | JUMPER-PAD-2-NOYES_SILK | PAD-JUMPER-2-NO_YES_SILK | No supported OOMP component family could be inferred. |
| SJ5 | JUMPER-PAD-2-NOYES_SILK | PAD-JUMPER-2-NO_YES_SILK | No supported OOMP component family could be inferred. |
| SJ6 | JUMPER-PAD-2-NOYES_SILK | PAD-JUMPER-2-NO_YES_SILK | No supported OOMP component family could be inferred. |
| SJ7 | JUMPER-PAD-2-NOYES_SILK | PAD-JUMPER-2-NO_YES_SILK | No supported OOMP component family could be inferred. |
| U1 | 6N138M | 8-SMD | No supported OOMP component family could be inferred. |
| U2 | 74AHC1G125 | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/MIDI_Shield)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2528e1) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_midi_shield_spark_fun_midi_shield_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [midi](../../navigation/board_pattern/interface/midi/README.md) / [sparkfun](../../navigation/board_pattern/interface/midi/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Spark Fun MIDI Shield modules">](oomp_normalized/presentation/module_square.svg)

[Isolation](#isolation-blocks) | [Communication](#communication-blocks) | [Indicator](#indicator-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks) | [Programming](#programming-blocks)

### Isolation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · MIDI input](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2528e1&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [isolation](../../navigation/functional_block/isolation/README.md) / [optocoupler](../../navigation/functional_block/isolation/optocoupler/README.md) / [sparkfun](../../navigation/functional_block/isolation/optocoupler/sparkfun/README.md) / [spar_2528e1](../../navigation/functional_block/isolation/optocoupler/sparkfun/spar_2528e1/README.md) | U1 6N138M (unmatched) · [R1 220](https://oom.lt/electronic_resistor_0603_220_ohm) · D1 MBRA140 (unmatched) · [R2 220](https://oom.lt/electronic_resistor_0603_220_ohm) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · MIDI output](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2528e1&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [buffer](../../navigation/functional_block/communication/buffer/README.md) / [74ahc1g125](../../navigation/functional_block/communication/buffer/74ahc1g125/README.md) / [sparkfun](../../navigation/functional_block/communication/buffer/74ahc1g125/sparkfun/README.md) / [spar_2528e1](../../navigation/functional_block/communication/buffer/74ahc1g125/sparkfun/spar_2528e1/README.md) | U2 74AHC1G125 (unmatched) · [R4 220](https://oom.lt/electronic_resistor_0603_220_ohm) · [R3 220](https://oom.lt/electronic_resistor_0603_220_ohm) |
| [B7 · Selector](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2528e1&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [uart](../../navigation/functional_block/communication/uart/README.md) / [selector](../../navigation/functional_block/communication/uart/selector/README.md) / [sparkfun](../../navigation/functional_block/communication/uart/selector/sparkfun/README.md) / [spar_2528e1](../../navigation/functional_block/communication/uart/selector/sparkfun/spar_2528e1/README.md) | SJ1 RX sel (unmatched) |
| [B8 · Selector](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2528e1&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [uart](../../navigation/functional_block/communication/uart/README.md) / [selector](../../navigation/functional_block/communication/uart/selector/README.md) / [sparkfun](../../navigation/functional_block/communication/uart/selector/sparkfun/README.md) / [spar_2528e1_b8](../../navigation/functional_block/communication/uart/selector/sparkfun/spar_2528e1_b8/README.md) | SJ2 TX sel (unmatched) |
| [B9 · Selector](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2528e1&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [uart](../../navigation/functional_block/communication/uart/README.md) / [selector](../../navigation/functional_block/communication/uart/selector/README.md) / [sparkfun](../../navigation/functional_block/communication/uart/selector/sparkfun/README.md) / [spar_2528e1_b9](../../navigation/functional_block/communication/uart/selector/sparkfun/spar_2528e1_b9/README.md) | SJ3 out/thru (unmatched) |
| [B10 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2528e1&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [uart](../../navigation/functional_block/communication/uart/README.md) / [switch](../../navigation/functional_block/communication/uart/switch/README.md) / [sparkfun](../../navigation/functional_block/communication/uart/switch/sparkfun/README.md) / [spar_2528e1](../../navigation/functional_block/communication/uart/switch/sparkfun/spar_2528e1/README.md) | S2 RUN/PROGRAM (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2528e1&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_2528e1](../../navigation/functional_block/indicator/activity/sparkfun/spar_2528e1/README.md) | [LED2 GREEN](https://oom.lt/electronic_led_0603_green) · [R6 330](https://oom.lt/electronic_resistor_0603_330_ohm) |
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2528e1&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_2528e1_b4](../../navigation/functional_block/indicator/activity/sparkfun/spar_2528e1_b4/README.md) | [LED1 RED](https://oom.lt/electronic_led_0603_red) · [R5 330](https://oom.lt/electronic_resistor_0603_330_ohm) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Potentiometer](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2528e1&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [potentiometer](../../navigation/functional_block/analog/potentiometer/README.md) / [sparkfun](../../navigation/functional_block/analog/potentiometer/sparkfun/README.md) / [spar_2528e1](../../navigation/functional_block/analog/potentiometer/sparkfun/spar_2528e1/README.md) | RV1 10k (unmatched) |
| [B6 · Potentiometer](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2528e1&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [potentiometer](../../navigation/functional_block/analog/potentiometer/README.md) / [sparkfun](../../navigation/functional_block/analog/potentiometer/sparkfun/README.md) / [spar_2528e1_b6](../../navigation/functional_block/analog/potentiometer/sparkfun/spar_2528e1_b6/README.md) | RV2 10k (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2528e1&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_2528e1](../../navigation/functional_block/configuration/strap/sparkfun/spar_2528e1/README.md) | SJ4 JUMPER-PAD-2-NOYES_SILK (unmatched) |
| [B12 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2528e1&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_2528e1_b12](../../navigation/functional_block/configuration/strap/sparkfun/spar_2528e1_b12/README.md) | SJ5 JUMPER-PAD-2-NOYES_SILK (unmatched) |
| [B13 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2528e1&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_2528e1_b13](../../navigation/functional_block/configuration/strap/sparkfun/spar_2528e1_b13/README.md) | SJ6 JUMPER-PAD-2-NOYES_SILK (unmatched) |
| [B14 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2528e1&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_2528e1_b14](../../navigation/functional_block/configuration/strap/sparkfun/spar_2528e1_b14/README.md) | SJ7 JUMPER-PAD-2-NOYES_SILK (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Arduino](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2528e1&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [arduino](../../navigation/functional_block/connector/header/arduino/README.md) / [sparkfun](../../navigation/functional_block/connector/header/arduino/sparkfun/README.md) / [spar_2528e1](../../navigation/functional_block/connector/header/arduino/sparkfun/spar_2528e1/README.md) | J3 UNO_R3_SHIELD (unmatched) |
| [B16 · Serial](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2528e1&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [serial](../../navigation/functional_block/connector/serial/README.md) / [sparkfun](../../navigation/functional_block/connector/serial/sparkfun/README.md) / [spar_2528e1](../../navigation/functional_block/connector/serial/sparkfun/spar_2528e1/README.md) | J1 MIDI IN (unmatched) |
| [B17 · Serial](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2528e1&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [serial](../../navigation/functional_block/connector/serial/README.md) / [sparkfun](../../navigation/functional_block/connector/serial/sparkfun/README.md) / [spar_2528e1_b17](../../navigation/functional_block/connector/serial/sparkfun/spar_2528e1_b17/README.md) | J2 MIDI OUT (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2528e1&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_7fe888_b4](../../navigation/functional_block/input/switch/sparkfun/spar_7fe888_b4/README.md) | S3 SWITCH-MOMENTARY-212MM (unmatched) |
| [B19 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2528e1&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_7fe888](../../navigation/functional_block/input/switch/sparkfun/spar_7fe888/README.md) | S4 SWITCH-MOMENTARY-212MM (unmatched) |
| [B20 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2528e1&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_2528e1](../../navigation/functional_block/input/switch/sparkfun/spar_2528e1/README.md) | S5 SWITCH-MOMENTARY-212MM (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2528e1&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [sparkfun](../../navigation/functional_block/programming/reset/sparkfun/README.md) / [spar_2528e1](../../navigation/functional_block/programming/reset/sparkfun/spar_2528e1/README.md) | S1 Reset (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

SJ1 and SJ2 select hardware or software serial. S2 gates hardware RX. SJ3 selects OUT or THRU. SJ4 to SJ7 can add supply links to the jacks.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

21 blocks · 103 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J3](oomp_normalized/presentation/functional_blocks.html#B15) | MIDI host | RX and TX or D8 and D9 can serve MIDI. A0/A1 take pot wipers. D2 to D4 connect buttons. |
<!-- catalogue-blocks:end -->
