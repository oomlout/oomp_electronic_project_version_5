# hardware/sparkpunk_sequencer

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_sparkpunk_sequencer_sparkpunk_sequencer_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **24 of 152 eligible references (15.8%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 59 other references. The PCB contains 157 footprints. The last render placed 9 component models. Check model coverage for JP100, Q800, C7, LED700, SJ1, VR800, IC1, C2, VR700, D701, D2, S3, LED1, D3, S1, LED200, VR400, Q100, SJ2, D801, IC3, Q900, Q400, D501, VR900, D101, C3, C6, Q300, S600, S900, D600, JP4, D500, SJ5, LED400, VR200, LED1000, S200, S100, LED100, VR500, LED800, LED900, SJ3, D700, D1000, Q500, D1, D400, SJ4, D1001, IC6, IC4, JP1, D901, IC5, D601, VR600, D401, Q600, JP7, Q200, LED600, D100, D200, LED300, S400, C11, D800, JP5, D900, S800, IC2, C4, D300, S700, VR300, JP2, C8, LED500, Q1000, C1, Q700, S500, S5, D201, VR1000, JP6, VR100, S300, C5, C10, D301, S1000, JP3, C9, BAT1. The match total includes 7 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP1, JP2, JP3, JP4, JP5, JP6, JP7, JP100 | 8 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| JP200, JP300, JP400, JP500, JP600, JP700, JP800, JP900, JP1000 | 9 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| RV1, RV2 | 2 | [`mechanical_mounting_hole_1_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_1_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| STANDOFF1, STANDOFF2, STANDOFF3, STANDOFF5, STANDOFF6 | 5 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BAT1 | 9V | BC9VPC_KIT | No supported OOMP component family could be inferred. |
| C1 | .1uf | CAP-PTH-SMALL-KIT | Component family was inferred, but package size was not. |
| C2 | 10uf | CPOL-RADIAL-10UF-25V-KIT | Component family was inferred, but package size was not. |
| C3 | 10uf | CPOL-RADIAL-10UF-25V-KIT | Component family was inferred, but package size was not. |
| C4 | 10uf | CPOL-RADIAL-10UF-25V-KIT | Component family was inferred, but package size was not. |
| C5 | .1uf | CAP-PTH-SMALL-KIT | Component family was inferred, but package size was not. |
| C6 | .1uf | CAP-PTH-SMALL-KIT | Component family was inferred, but package size was not. |
| C7 | .1uf | CAP-PTH-SMALL-KIT | Component family was inferred, but package size was not. |
| C8 | .1uf | CAP-PTH-SMALL-KIT | Component family was inferred, but package size was not. |
| C9 | 1000uf/25V | CPOL-RADIAL-1000UF-25V-KIT | Component family was inferred, but package size was not. |
| C10 | 1nf | CAP-PTH-SMALL-KIT | Component family was inferred, but package size was not. |
| C11 | .1uf | CAP-PTH-SMALL-KIT | Component family was inferred, but package size was not. |
| D1 | 1n4148 | DIODE-1N4148-KIT | Component family was inferred, but package size was not. |
| D2 | 1n4148 | DIODE-1N4148-KIT | Component family was inferred, but package size was not. |
| D3 | 1N5819 | DIODE-1N4001-KIT | Component family was inferred, but package size was not. |
| D100 | 1N5819 | DIODE-1N4001-KIT | Component family was inferred, but package size was not. |
| D101 | 1N5819 | DIODE-1N4001-KIT | Component family was inferred, but package size was not. |
| D200 | 1N5819 | DIODE-1N4001-KIT | Component family was inferred, but package size was not. |
| D201 | 1N5819 | DIODE-1N4001-KIT | Component family was inferred, but package size was not. |
| D300 | 1N5819 | DIODE-1N4001-KIT | Component family was inferred, but package size was not. |
| D301 | 1N5819 | DIODE-1N4001-KIT | Component family was inferred, but package size was not. |
| D400 | 1N5819 | DIODE-1N4001-KIT | Component family was inferred, but package size was not. |
| D401 | 1N5819 | DIODE-1N4001-KIT | Component family was inferred, but package size was not. |
| D500 | 1N5819 | DIODE-1N4001-KIT | Component family was inferred, but package size was not. |
| D501 | 1N5819 | DIODE-1N4001-KIT | Component family was inferred, but package size was not. |
| D600 | 1N5819 | DIODE-1N4001-KIT | Component family was inferred, but package size was not. |
| D601 | 1N5819 | DIODE-1N4001-KIT | Component family was inferred, but package size was not. |
| D700 | 1N5819 | DIODE-1N4001-KIT | Component family was inferred, but package size was not. |
| D701 | 1N5819 | DIODE-1N4001-KIT | Component family was inferred, but package size was not. |
| D800 | 1N5819 | DIODE-1N4001-KIT | Component family was inferred, but package size was not. |
| D801 | 1N5819 | DIODE-1N4001-KIT | Component family was inferred, but package size was not. |
| D900 | 1N5819 | DIODE-1N4001-KIT | Component family was inferred, but package size was not. |
| D901 | 1N5819 | DIODE-1N4001-KIT | Component family was inferred, but package size was not. |
| D1000 | 1N5819 | DIODE-1N4001-KIT | Component family was inferred, but package size was not. |
| D1001 | 1N5819 | DIODE-1N4001-KIT | Component family was inferred, but package size was not. |
| IC1 | 7555 | DIP08-KIT | No supported OOMP component family could be inferred. |
| IC2 | LM358 | DIP08-KIT | No supported OOMP component family could be inferred. |
| IC3 | LM358 | DIP08-KIT | No supported OOMP component family could be inferred. |
| IC4 | LM358 | DIP08-KIT | No supported OOMP component family could be inferred. |
| IC5 | CD4013B | DIL14-KIT | No supported OOMP component family could be inferred. |
| IC6 | CD4017 | DIL16-KIT | No supported OOMP component family could be inferred. |
| LED1 | RED | LED5MM-KIT | Component family was inferred, but package size was not. |
| LED100 | RED | LED5MM-KIT | Component family was inferred, but package size was not. |
| LED200 | RED | LED5MM-KIT | Component family was inferred, but package size was not. |
| LED300 | RED | LED5MM-KIT | Component family was inferred, but package size was not. |
| LED400 | RED | LED5MM-KIT | Component family was inferred, but package size was not. |
| LED500 | RED | LED5MM-KIT | Component family was inferred, but package size was not. |
| LED600 | RED | LED5MM-KIT | Component family was inferred, but package size was not. |
| LED700 | RED | LED5MM-KIT | Component family was inferred, but package size was not. |
| LED800 | RED | LED5MM-KIT | Component family was inferred, but package size was not. |
| LED900 | RED | LED5MM-KIT | Component family was inferred, but package size was not. |
| LED1000 | RED | LED5MM-KIT | Component family was inferred, but package size was not. |
| Q100 | 2N3904 | TO-92-AMMO | Component family was inferred, but package size was not. |
| Q200 | 2N3904 | TO-92-AMMO | Component family was inferred, but package size was not. |
| Q300 | 2N3904 | TO-92-AMMO | Component family was inferred, but package size was not. |
| Q400 | 2N3904 | TO-92-AMMO | Component family was inferred, but package size was not. |
| Q500 | 2N3904 | TO-92-AMMO | Component family was inferred, but package size was not. |
| Q600 | 2N3904 | TO-92-AMMO | Component family was inferred, but package size was not. |
| Q700 | 2N3904 | TO-92-AMMO | Component family was inferred, but package size was not. |
| Q800 | 2N3904 | TO-92-AMMO | Component family was inferred, but package size was not. |
| Q900 | 2N3904 | TO-92-AMMO | Component family was inferred, but package size was not. |
| Q1000 | 2N3904 | TO-92-AMMO | Component family was inferred, but package size was not. |
| R1 | 470 | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R2 | 100k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R3 | 100k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R4 | 10k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R5 | 47k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R6 | 2.2k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R7 | 10k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R9 | 1k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R10 | 1k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R12 | 10k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R13 | 47k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R14 | 100k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R15 | 47 | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R16 | 100k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R17 | 22k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R18 | 22k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R19 | 2.2k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R20 | 47k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R21 | 10k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R22 | 1k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R23 | 10k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R24 | 10k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R25 | 10k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R26 | 1k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R27 | 100k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R28 | 100k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R29 | 33k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R30 | 22k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R100 | 2.2k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R200 | 2.2k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R300 | 2.2k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R400 | 2.2k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R500 | 2.2k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R600 | 2.2k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R700 | 2.2k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R800 | 2.2k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R900 | 2.2k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R1000 | 2.2k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| S1 | SPDT | SWITCH-SPDT_KIT | No supported OOMP component family could be inferred. |
| S3 | Play Button | TACTILE-PTH-LED-12MM-EZ | Component family was inferred, but package size was not. |
| S5 | SPDT | SWITCH-SPDT_KIT | No supported OOMP component family could be inferred. |
| S100 | SPDT | SWITCH-SPDT_KIT | No supported OOMP component family could be inferred. |
| S200 | SPDT | SWITCH-SPDT_KIT | No supported OOMP component family could be inferred. |
| S300 | SPDT | SWITCH-SPDT_KIT | No supported OOMP component family could be inferred. |
| S400 | SPDT | SWITCH-SPDT_KIT | No supported OOMP component family could be inferred. |
| S500 | SPDT | SWITCH-SPDT_KIT | No supported OOMP component family could be inferred. |
| S600 | SPDT | SWITCH-SPDT_KIT | No supported OOMP component family could be inferred. |
| S700 | SPDT | SWITCH-SPDT_KIT | No supported OOMP component family could be inferred. |
| S800 | SPDT | SWITCH-SPDT_KIT | No supported OOMP component family could be inferred. |
| S900 | SPDT | SWITCH-SPDT_KIT | No supported OOMP component family could be inferred. |
| S1000 | SPDT | SWITCH-SPDT_KIT | No supported OOMP component family could be inferred. |
| SJ1 | RUN-N.C. | SJ_2S-TRACE-PTH | No supported OOMP component family could be inferred. |
| SJ2 | STOP-N.C. | SJ_2S-TRACE-PTH | No supported OOMP component family could be inferred. |
| SJ3 | CLK-N.C. | SJ_2S-TRACE-PTH | No supported OOMP component family could be inferred. |
| SJ4 | BTN-N.C. | SJ_2S-TRACE-PTH | No supported OOMP component family could be inferred. |
| SJ5 | ONE-SHOT-N.O. | SJ_2S-PTH | No supported OOMP component family could be inferred. |
| VR100 | 10K | SLIDER-MEDIUM-KIT | No supported OOMP component family could be inferred. |
| VR200 | 10K | SLIDER-MEDIUM-KIT | No supported OOMP component family could be inferred. |
| VR300 | 10K | SLIDER-MEDIUM-KIT | No supported OOMP component family could be inferred. |
| VR400 | 10K | SLIDER-MEDIUM-KIT | No supported OOMP component family could be inferred. |
| VR500 | 10K | SLIDER-MEDIUM-KIT | No supported OOMP component family could be inferred. |
| VR600 | 10K | SLIDER-MEDIUM-KIT | No supported OOMP component family could be inferred. |
| VR700 | 10K | SLIDER-MEDIUM-KIT | No supported OOMP component family could be inferred. |
| VR800 | 10K | SLIDER-MEDIUM-KIT | No supported OOMP component family could be inferred. |
| VR900 | 10K | SLIDER-MEDIUM-KIT | No supported OOMP component family could be inferred. |
| VR1000 | 10K | SLIDER-MEDIUM-KIT | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Sparkpunk_Sequencer)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_sparkpunk_sequencer_sparkpunk_sequencer_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [audio](../../navigation/board_pattern/audio/README.md) / [sequencer](../../navigation/board_pattern/audio/sequencer/README.md) / [example_0001](../board_pattern_audio_sequencer/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="sparkpunk sequencer modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0377/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0421/README.md) |

[Timer](#circuit-1) | [Flip flop](#circuit-2) | [Counter](#circuit-3) | [Activity](#circuit-4) | [Amplifier](#circuit-5) | [Capacitor](#circuit-6) | [Diode](#circuit-7) | [Potentiometer](#circuit-8) | [Rail bias](#circuit-9) | [Resistor](#circuit-10) | [Transistor](#circuit-11) | [Holder](#circuit-12) | [Data only header](#circuit-13) | [Return only header](#circuit-14) | [Data only header](#circuit-15) | [Power header](#circuit-16) | [Switch](#circuit-17) | [VCC rail bypass](#circuit-18)

<a name="circuit-1"></a>
### Timer · IC1 · 7555

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Timer · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [timer](../../navigation/functional_block/clock/timer/README.md) / [example_0002](../functional_block_clock_timer/example/example_0002/README.md) | IC1 7555 (unmatched) · R1 470 (unmatched) · [RV1 10k](https://oom.lt/mechanical_mounting_hole_1_mm_round_plated) · C2 10uf (unmatched) · C4 10uf (unmatched) |

<a name="circuit-2"></a>
### Flip flop · IC5 · CD4013B

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Flip flop · IC5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [flip_flop](../../navigation/functional_block/logic/flip_flop/README.md) / [example_0001](../functional_block_logic_flip_flop/example/example_0001/README.md) | IC5 CD4013B (unmatched) · R2 100k (unmatched) · SJ1 RUN-N.C. (unmatched) · SJ2 STOP-N.C. (unmatched) · SJ3 CLK-N.C. (unmatched) · SJ4 BTN-N.C. (unmatched) · SJ5 ONE-SHOT-N.O. (unmatched) |

<a name="circuit-3"></a>
### Counter · IC6 · CD4017

The counter advances on clock pulses.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Counter · IC6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [counter](../../navigation/functional_block/logic/counter/README.md) / [example_0002](../functional_block_logic_counter/example/example_0002/README.md) | IC6 CD4017 (unmatched) · R3 100k (unmatched) |

<a name="circuit-4"></a>
### Activity · 11 × RED · Play Button

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Activity · S3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0624](../functional_block_indicator_activity/example/example_0624/README.md) | S3 Play Button (unmatched) · R6 2.2k (unmatched) |
| [B5 · Activity · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0631](../functional_block_indicator_activity/example/example_0631/README.md) | LED1 RED (unmatched) · R19 2.2k (unmatched) |
| [B6 · Activity · LED100](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0632](../functional_block_indicator_activity/example/example_0632/README.md) | LED100 RED (unmatched) · R100 2.2k (unmatched) |
| [B7 · Activity · LED1000](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0633](../functional_block_indicator_activity/example/example_0633/README.md) | LED1000 RED (unmatched) · R1000 2.2k (unmatched) |
| [B8 · Activity · LED200](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0634](../functional_block_indicator_activity/example/example_0634/README.md) | LED200 RED (unmatched) · R200 2.2k (unmatched) |
| [B9 · Activity · LED300](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0635](../functional_block_indicator_activity/example/example_0635/README.md) | LED300 RED (unmatched) · R300 2.2k (unmatched) |
| [B10 · Activity · LED400](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0625](../functional_block_indicator_activity/example/example_0625/README.md) | LED400 RED (unmatched) · R400 2.2k (unmatched) |
| [B11 · Activity · LED500](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0626](../functional_block_indicator_activity/example/example_0626/README.md) | LED500 RED (unmatched) · R500 2.2k (unmatched) |
| [B12 · Activity · LED600](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0627](../functional_block_indicator_activity/example/example_0627/README.md) | LED600 RED (unmatched) · R600 2.2k (unmatched) |
| [B13 · Activity · LED700](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0628](../functional_block_indicator_activity/example/example_0628/README.md) | LED700 RED (unmatched) · R700 2.2k (unmatched) |
| [B14 · Activity · LED800](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0629](../functional_block_indicator_activity/example/example_0629/README.md) | LED800 RED (unmatched) · R800 2.2k (unmatched) |
| [B15 · Activity · LED900](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0630](../functional_block_indicator_activity/example/example_0630/README.md) | LED900 RED (unmatched) · R900 2.2k (unmatched) |

<a name="circuit-5"></a>
### Amplifier · 3 × LM358

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Amplifier · IC2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [amplifier](../../navigation/functional_block/analog/amplifier/README.md) / [example_0024](../functional_block_analog_amplifier/example/example_0024/README.md) | IC2 LM358 (unmatched) |
| [B17 · Amplifier · IC3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [amplifier](../../navigation/functional_block/analog/amplifier/README.md) / [example_0025](../functional_block_analog_amplifier/example/example_0025/README.md) | IC3 LM358 (unmatched) |
| [B18 · Amplifier · IC4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [amplifier](../../navigation/functional_block/analog/amplifier/README.md) / [example_0026](../functional_block_analog_amplifier/example/example_0026/README.md) | IC4 LM358 (unmatched) |

<a name="circuit-6"></a>
### Capacitor · 3 × .1uf · 10uf + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Capacitor · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1220](../functional_block_analog_capacitor/example/example_1220/README.md) | C1 .1uf (unmatched) |
| [B20 · Capacitor · C11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1221](../functional_block_analog_capacitor/example/example_1221/README.md) | C11 .1uf (unmatched) |
| [B21 · Capacitor · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1222](../functional_block_analog_capacitor/example/example_1222/README.md) | C8 .1uf (unmatched) |
| [B22 · Capacitor · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1223](../functional_block_analog_capacitor/example/example_1223/README.md) | C3 10uf (unmatched) |
| [B23 · Capacitor · C10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1224](../functional_block_analog_capacitor/example/example_1224/README.md) | C10 1nf (unmatched) |

<a name="circuit-7"></a>
### Diode · 21 × 1N5819 · 2 × 1n4148

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Diode · D100](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0447](../functional_block_analog_diode/example/example_0447/README.md) | D100 1N5819 (unmatched) |
| [B25 · Diode · D1000](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0448](../functional_block_analog_diode/example/example_0448/README.md) | D1000 1N5819 (unmatched) |
| [B26 · Diode · D1001](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0449](../functional_block_analog_diode/example/example_0449/README.md) | D1001 1N5819 (unmatched) |
| [B27 · Diode · D101](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0450](../functional_block_analog_diode/example/example_0450/README.md) | D101 1N5819 (unmatched) |
| [B28 · Diode · D200](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0451](../functional_block_analog_diode/example/example_0451/README.md) | D200 1N5819 (unmatched) |
| [B29 · Diode · D201](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0452](../functional_block_analog_diode/example/example_0452/README.md) | D201 1N5819 (unmatched) |
| [B30 · Diode · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0453](../functional_block_analog_diode/example/example_0453/README.md) | D3 1N5819 (unmatched) |
| [B31 · Diode · D300](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0454](../functional_block_analog_diode/example/example_0454/README.md) | D300 1N5819 (unmatched) |
| [B32 · Diode · D301](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0455](../functional_block_analog_diode/example/example_0455/README.md) | D301 1N5819 (unmatched) |
| [B33 · Diode · D400](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0456](../functional_block_analog_diode/example/example_0456/README.md) | D400 1N5819 (unmatched) |
| [B34 · Diode · D401](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0457](../functional_block_analog_diode/example/example_0457/README.md) | D401 1N5819 (unmatched) |
| [B35 · Diode · D500](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0458](../functional_block_analog_diode/example/example_0458/README.md) | D500 1N5819 (unmatched) |
| [B36 · Diode · D501](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0459](../functional_block_analog_diode/example/example_0459/README.md) | D501 1N5819 (unmatched) |
| [B37 · Diode · D600](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0460](../functional_block_analog_diode/example/example_0460/README.md) | D600 1N5819 (unmatched) |
| [B38 · Diode · D601](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0461](../functional_block_analog_diode/example/example_0461/README.md) | D601 1N5819 (unmatched) |
| [B39 · Diode · D700](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0462](../functional_block_analog_diode/example/example_0462/README.md) | D700 1N5819 (unmatched) |
| [B40 · Diode · D701](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0463](../functional_block_analog_diode/example/example_0463/README.md) | D701 1N5819 (unmatched) |
| [B41 · Diode · D800](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B41)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0464](../functional_block_analog_diode/example/example_0464/README.md) | D800 1N5819 (unmatched) |
| [B42 · Diode · D801](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B42)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0465](../functional_block_analog_diode/example/example_0465/README.md) | D801 1N5819 (unmatched) |
| [B43 · Diode · D900](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B43)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0466](../functional_block_analog_diode/example/example_0466/README.md) | D900 1N5819 (unmatched) |
| [B44 · Diode · D901](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B44)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0467](../functional_block_analog_diode/example/example_0467/README.md) | D901 1N5819 (unmatched) |
| [B45 · Diode · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B45)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0468](../functional_block_analog_diode/example/example_0468/README.md) | D1 1n4148 (unmatched) |
| [B46 · Diode · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B46)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0469](../functional_block_analog_diode/example/example_0469/README.md) | D2 1n4148 (unmatched) |

<a name="circuit-8"></a>
### Potentiometer · 10 × 10K · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B47 · Potentiometer · VR100](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B47)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [potentiometer](../../navigation/functional_block/analog/potentiometer/README.md) / [example_0012](../functional_block_analog_potentiometer/example/example_0012/README.md) | VR100 10K (unmatched) |
| [B48 · Potentiometer · VR1000](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B48)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [potentiometer](../../navigation/functional_block/analog/potentiometer/README.md) / [example_0013](../functional_block_analog_potentiometer/example/example_0013/README.md) | VR1000 10K (unmatched) |
| [B49 · Potentiometer · VR200](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B49)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [potentiometer](../../navigation/functional_block/analog/potentiometer/README.md) / [example_0014](../functional_block_analog_potentiometer/example/example_0014/README.md) | VR200 10K (unmatched) |
| [B50 · Potentiometer · VR300](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B50)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [potentiometer](../../navigation/functional_block/analog/potentiometer/README.md) / [example_0015](../functional_block_analog_potentiometer/example/example_0015/README.md) | VR300 10K (unmatched) |
| [B51 · Potentiometer · VR400](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B51)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [potentiometer](../../navigation/functional_block/analog/potentiometer/README.md) / [example_0016](../functional_block_analog_potentiometer/example/example_0016/README.md) | VR400 10K (unmatched) |
| [B52 · Potentiometer · VR500](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B52)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [potentiometer](../../navigation/functional_block/analog/potentiometer/README.md) / [example_0017](../functional_block_analog_potentiometer/example/example_0017/README.md) | VR500 10K (unmatched) |
| [B53 · Potentiometer · VR600](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B53)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [potentiometer](../../navigation/functional_block/analog/potentiometer/README.md) / [example_0018](../functional_block_analog_potentiometer/example/example_0018/README.md) | VR600 10K (unmatched) |
| [B54 · Potentiometer · VR700](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B54)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [potentiometer](../../navigation/functional_block/analog/potentiometer/README.md) / [example_0019](../functional_block_analog_potentiometer/example/example_0019/README.md) | VR700 10K (unmatched) |
| [B55 · Potentiometer · VR800](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B55)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [potentiometer](../../navigation/functional_block/analog/potentiometer/README.md) / [example_0020](../functional_block_analog_potentiometer/example/example_0020/README.md) | VR800 10K (unmatched) |
| [B56 · Potentiometer · VR900](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B56)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [potentiometer](../../navigation/functional_block/analog/potentiometer/README.md) / [example_0021](../functional_block_analog_potentiometer/example/example_0021/README.md) | VR900 10K (unmatched) |
| [B57 · Potentiometer · RV2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B57)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [potentiometer](../../navigation/functional_block/analog/potentiometer/README.md) / [example_0022](../functional_block_analog_potentiometer/example/example_0022/README.md) | [RV2 10k](https://oom.lt/mechanical_mounting_hole_1_mm_round_plated) |

<a name="circuit-9"></a>
### Rail bias · 6 × 10k · 2 × 100k + 3 more

| Circuit and taxonomy | Components |
|---|---|
| [B58 · Rail bias · R14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B58)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1442](../functional_block_analog_rail_bias/example/example_1442/README.md) | R14 100k (unmatched) |
| [B59 · Rail bias · R16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B59)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1443](../functional_block_analog_rail_bias/example/example_1443/README.md) | R16 100k (unmatched) |
| [B60 · Rail bias · R12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B60)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1444](../functional_block_analog_rail_bias/example/example_1444/README.md) | R12 10k (unmatched) |
| [B61 · Rail bias · R23](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B61)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1445](../functional_block_analog_rail_bias/example/example_1445/README.md) | R23 10k (unmatched) |
| [B62 · Rail bias · R24](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B62)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1446](../functional_block_analog_rail_bias/example/example_1446/README.md) | R24 10k (unmatched) |
| [B63 · Rail bias · R25](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B63)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1447](../functional_block_analog_rail_bias/example/example_1447/README.md) | R25 10k (unmatched) |
| [B64 · Rail bias · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B64)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1448](../functional_block_analog_rail_bias/example/example_1448/README.md) | R4 10k (unmatched) |
| [B65 · Rail bias · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B65)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1449](../functional_block_analog_rail_bias/example/example_1449/README.md) | R7 10k (unmatched) |
| [B66 · Rail bias · R17](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B66)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1450](../functional_block_analog_rail_bias/example/example_1450/README.md) | R17 22k (unmatched) |
| [B67 · Rail bias · R29](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B67)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1451](../functional_block_analog_rail_bias/example/example_1451/README.md) | R29 33k (unmatched) |
| [B68 · Rail bias · R20](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B68)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1452](../functional_block_analog_rail_bias/example/example_1452/README.md) | R20 47k (unmatched) |
| [B69 · Rail bias · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B69)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1453](../functional_block_analog_rail_bias/example/example_1453/README.md) | R5 47k (unmatched) |

<a name="circuit-10"></a>
### Resistor · 4 × 1k · 2 × 100k + 4 more

| Circuit and taxonomy | Components |
|---|---|
| [B70 · Resistor · R27](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B70)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0859](../functional_block_analog_resistor/example/example_0859/README.md) | R27 100k (unmatched) |
| [B71 · Resistor · R28](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B71)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0860](../functional_block_analog_resistor/example/example_0860/README.md) | R28 100k (unmatched) |
| [B72 · Resistor · R21](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B72)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0861](../functional_block_analog_resistor/example/example_0861/README.md) | R21 10k (unmatched) |
| [B73 · Resistor · R10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B73)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0862](../functional_block_analog_resistor/example/example_0862/README.md) | R10 1k (unmatched) |
| [B74 · Resistor · R22](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B74)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0863](../functional_block_analog_resistor/example/example_0863/README.md) | R22 1k (unmatched) |
| [B75 · Resistor · R26](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B75)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0864](../functional_block_analog_resistor/example/example_0864/README.md) | R26 1k (unmatched) |
| [B76 · Resistor · R9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B76)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0865](../functional_block_analog_resistor/example/example_0865/README.md) | R9 1k (unmatched) |
| [B77 · Resistor · R18](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B77)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0866](../functional_block_analog_resistor/example/example_0866/README.md) | R18 22k (unmatched) |
| [B78 · Resistor · R30](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B78)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0867](../functional_block_analog_resistor/example/example_0867/README.md) | R30 22k (unmatched) |
| [B79 · Resistor · R15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B79)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0868](../functional_block_analog_resistor/example/example_0868/README.md) | R15 47 (unmatched) |
| [B80 · Resistor · R13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B80)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0869](../functional_block_analog_resistor/example/example_0869/README.md) | R13 47k (unmatched) |

<a name="circuit-11"></a>
### Transistor · 10 × 2N3904

| Circuit and taxonomy | Components |
|---|---|
| [B81 · Transistor · Q100](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B81)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [example_0238](../functional_block_analog_transistor/example/example_0238/README.md) | Q100 2N3904 (unmatched) |
| [B82 · Transistor · Q1000](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B82)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [example_0239](../functional_block_analog_transistor/example/example_0239/README.md) | Q1000 2N3904 (unmatched) |
| [B83 · Transistor · Q200](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B83)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [example_0240](../functional_block_analog_transistor/example/example_0240/README.md) | Q200 2N3904 (unmatched) |
| [B84 · Transistor · Q300](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B84)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [example_0241](../functional_block_analog_transistor/example/example_0241/README.md) | Q300 2N3904 (unmatched) |
| [B85 · Transistor · Q400](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B85)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [example_0242](../functional_block_analog_transistor/example/example_0242/README.md) | Q400 2N3904 (unmatched) |
| [B86 · Transistor · Q500](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B86)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [example_0243](../functional_block_analog_transistor/example/example_0243/README.md) | Q500 2N3904 (unmatched) |
| [B87 · Transistor · Q600](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B87)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [example_0244](../functional_block_analog_transistor/example/example_0244/README.md) | Q600 2N3904 (unmatched) |
| [B88 · Transistor · Q700](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B88)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [example_0245](../functional_block_analog_transistor/example/example_0245/README.md) | Q700 2N3904 (unmatched) |
| [B89 · Transistor · Q800](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B89)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [example_0246](../functional_block_analog_transistor/example/example_0246/README.md) | Q800 2N3904 (unmatched) |
| [B90 · Transistor · Q900](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B90)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [example_0247](../functional_block_analog_transistor/example/example_0247/README.md) | Q900 2N3904 (unmatched) |

<a name="circuit-12"></a>
### Holder · BAT1 · 9V

| Circuit and taxonomy | Components |
|---|---|
| [B91 · Holder · BAT1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B91)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [holder](../../navigation/functional_block/battery/holder/README.md) / [example_0002](../functional_block_battery_holder/example/example_0002/README.md) | BAT1 9V (unmatched) |

<a name="circuit-13"></a>
### Data only header · 6 × 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B92 · Data only header · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B92)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2112](../functional_block_connector_header/example/example_2112/README.md)<br>JP5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [JP5 CV](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B93 · Data only header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B93)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2121](../functional_block_connector_header/example/example_2121/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [JP2 CV1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B94 · Data only header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B94)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2122](../functional_block_connector_header/example/example_2122/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [JP4 CV2](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B95 · Data only header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B95)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2123](../functional_block_connector_header/example/example_2123/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [JP1 GATE](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B97 · Data only header · JP100](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B97)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2124](../functional_block_connector_header/example/example_2124/README.md)<br>JP100 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [JP100 STEP1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B107 · Data only header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B107)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2120](../functional_block_connector_header/example/example_2120/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [JP3 TEMPO_CV](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-14"></a>
### Return only header · JP7 · 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B96 · Return only header · JP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B96)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1424](../functional_block_connector_header/example/example_1424/README.md)<br>JP7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [ground](../../navigation/functional_block/connector/ground/README.md) / [header](../../navigation/functional_block/connector/ground/header/README.md) | [JP7 GND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-15"></a>
### Data only header · 9 × 2 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B98 · Data only header · JP1000](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B98)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2125](../functional_block_connector_header/example/example_2125/README.md)<br>JP1000 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP1000 STEP10](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B99 · Data only header · JP200](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B99)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2126](../functional_block_connector_header/example/example_2126/README.md)<br>JP200 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP200 STEP2](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B100 · Data only header · JP300](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B100)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2113](../functional_block_connector_header/example/example_2113/README.md)<br>JP300 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP300 STEP3](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B101 · Data only header · JP400](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B101)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2114](../functional_block_connector_header/example/example_2114/README.md)<br>JP400 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP400 STEP4](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B102 · Data only header · JP500](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B102)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2115](../functional_block_connector_header/example/example_2115/README.md)<br>JP500 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP500 STEP5](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B103 · Data only header · JP600](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B103)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2116](../functional_block_connector_header/example/example_2116/README.md)<br>JP600 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP600 STEP6](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B104 · Data only header · JP700](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B104)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2117](../functional_block_connector_header/example/example_2117/README.md)<br>JP700 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP700 STEP7](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B105 · Data only header · JP800](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B105)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2118](../functional_block_connector_header/example/example_2118/README.md)<br>JP800 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP800 STEP8](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B106 · Data only header · JP900](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B106)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2119](../functional_block_connector_header/example/example_2119/README.md)<br>JP900 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP900 STEP9](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-16"></a>
### Power header · JP6 · 1 pads

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B108 · Power header · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B108)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1435](../functional_block_connector_header/example/example_1435/README.md)<br>JP6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) | [JP6 VCC](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-17"></a>
### Switch · 12 × SPDT

| Circuit and taxonomy | Components |
|---|---|
| [B109 · Switch · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B109)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0559](../functional_block_input_switch/example/example_0559/README.md) | S1 SPDT (unmatched) |
| [B110 · Switch · S100](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B110)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0560](../functional_block_input_switch/example/example_0560/README.md) | S100 SPDT (unmatched) |
| [B111 · Switch · S1000](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B111)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0561](../functional_block_input_switch/example/example_0561/README.md) | S1000 SPDT (unmatched) |
| [B112 · Switch · S200](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B112)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0562](../functional_block_input_switch/example/example_0562/README.md) | S200 SPDT (unmatched) |
| [B113 · Switch · S300](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B113)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0563](../functional_block_input_switch/example/example_0563/README.md) | S300 SPDT (unmatched) |
| [B114 · Switch · S400](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B114)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0564](../functional_block_input_switch/example/example_0564/README.md) | S400 SPDT (unmatched) |
| [B115 · Switch · S5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B115)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0565](../functional_block_input_switch/example/example_0565/README.md) | S5 SPDT (unmatched) |
| [B116 · Switch · S500](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B116)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0566](../functional_block_input_switch/example/example_0566/README.md) | S500 SPDT (unmatched) |
| [B117 · Switch · S600](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B117)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0567](../functional_block_input_switch/example/example_0567/README.md) | S600 SPDT (unmatched) |
| [B118 · Switch · S700](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B118)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0568](../functional_block_input_switch/example/example_0568/README.md) | S700 SPDT (unmatched) |
| [B119 · Switch · S800](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B119)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0569](../functional_block_input_switch/example/example_0569/README.md) | S800 SPDT (unmatched) |
| [B120 · Switch · S900](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B120)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0570](../functional_block_input_switch/example/example_0570/README.md) | S900 SPDT (unmatched) |

<a name="circuit-18"></a>
### VCC rail bypass · 3 × .1uf · 1000uf/25V

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B121 · VCC rail bypass · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B121)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1161](../functional_block_power_supply_bypass/example/example_1161/README.md) | C5 .1uf (unmatched) |
| [B122 · VCC rail bypass · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B122)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1161](../functional_block_power_supply_bypass/example/example_1161/README.md) | C6 .1uf (unmatched) |
| [B123 · VCC rail bypass · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B123)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1161](../functional_block_power_supply_bypass/example/example_1161/README.md) | C7 .1uf (unmatched) |
| [B124 · VCC rail bypass · C9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75cf1d&block=B124)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1162](../functional_block_power_supply_bypass/example/example_1162/README.md) | C9 1000uf/25V (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

SJ1 to SJ4 link run, stop, clock and button paths. SJ5 can return LASTSTEP to IC5. Check all link states.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

124 blocks · 372 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP5](oomp_normalized/presentation/functional_blocks.html#B92) | Control voltage | IC3B feedback and output node. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B93) | CV1 | IC2A output through R10. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B94) | CV2 | IC2A output through R26. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B95) | Gate | IC2B output through R15. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B96) | Return | Ground shared by BAT1 and the analog and logic stages. |
| [JP100](oomp_normalized/presentation/functional_blocks.html#B97) | First step | STEP1 connects to the first IC6 output. |
| [JP1000](oomp_normalized/presentation/functional_blocks.html#B98) | Step 10 | STEP10 and LASTSTEP are separate contacts. A link can feed this count to the one-shot path via SJ5. |
| [JP200](oomp_normalized/presentation/functional_blocks.html#B99) | Step 2 | STEP2 and LASTSTEP are separate contacts. A link can feed this count to the one-shot path via SJ5. |
| [JP300](oomp_normalized/presentation/functional_blocks.html#B100) | Step 3 | STEP3 and LASTSTEP are separate contacts. A link can feed this count to the one-shot path via SJ5. |
| [JP400](oomp_normalized/presentation/functional_blocks.html#B101) | Step 4 | STEP4 and LASTSTEP are separate contacts. A link can feed this count to the one-shot path via SJ5. |
| [JP500](oomp_normalized/presentation/functional_blocks.html#B102) | Step 5 | STEP5 and LASTSTEP are separate contacts. A link can feed this count to the one-shot path via SJ5. |
| [JP600](oomp_normalized/presentation/functional_blocks.html#B103) | Step 6 | STEP6 and LASTSTEP are separate contacts. A link can feed this count to the one-shot path via SJ5. |
| [JP700](oomp_normalized/presentation/functional_blocks.html#B104) | Step 7 | STEP7 and LASTSTEP are separate contacts. A link can feed this count to the one-shot path via SJ5. |
| [JP800](oomp_normalized/presentation/functional_blocks.html#B105) | Step 8 | STEP8 and LASTSTEP are separate contacts. A link can feed this count to the one-shot path via SJ5. |
| [JP900](oomp_normalized/presentation/functional_blocks.html#B106) | Step 9 | STEP9 and LASTSTEP are separate contacts. A link can feed this count to the one-shot path via SJ5. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B107) | Tempo control | IC1 control input changes the timer threshold. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B108) | Supply | VCC shared by the timer, logic and amplifiers. |
<!-- catalogue-blocks:end -->
