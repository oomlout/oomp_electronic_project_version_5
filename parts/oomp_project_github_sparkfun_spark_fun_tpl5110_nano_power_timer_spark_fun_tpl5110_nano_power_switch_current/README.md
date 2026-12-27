# Hardware/SparkFun_TPL5110_Nano_Power_Switch

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_tpl5110_nano_power_timer_spark_fun_tpl5110_nano_power_switch_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **4 of 15 eligible references (26.7%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 57 other references. The PCB contains 62 footprints. The last render placed 4 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2 | 1 | [`electronic_resistor_0603_22000_ohm`](https://oom.lt/electronic_resistor_0603_22000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R6 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | JST_2MM_MALE | JST-2-SMD | No supported OOMP component family could be inferred. |
| Q1 | 1.1A/60V/600mΩ | SOT23-3 | Component family was inferred, but package size was not. |
| R1 | 16.2k | 0603 | The exact normalized component is not present in the OOMP parts directory. |
| R3 | 93.1k | 0603 | The exact normalized component is not present in the OOMP parts directory. |
| R4 | 124k | 0603 | The exact normalized component is not present in the OOMP parts directory. |
| R5 | 169K | 0603 | The exact normalized component is not present in the OOMP parts directory. |
| R7 |   | 0603 | The component value could not be normalized into an OOMP ID. |
| R8 |   | AXIAL-0.3 | Component family was inferred, but package size was not. |
| S1 | MOMENTARY-SWITCH-SPST-SMD-5.2MM-TALL | TACTILE_SWITCH_SMD_5.2MM | No supported OOMP component family could be inferred. |
| SW1 | DIP-06 | DIPSWITCH-06-SMD | No supported OOMP component family could be inferred. |
| U1 | TPL5110 | SOT23-6 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun_TPL5110_Nano_Power_Timer)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9bd48c) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_tpl5110_nano_power_timer_spark_fun_tpl5110_nano_power_switch_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [power_switch](../../navigation/board_pattern/power_switch/README.md) / [timer](../../navigation/board_pattern/power_switch/timer/README.md) / [sparkfun](../../navigation/board_pattern/power_switch/timer/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Spark Fun TPL5110 Nano Power Switch modules">](oomp_normalized/presentation/module_square.svg)

[Configuration](#configuration-blocks) | [Indicator](#indicator-blocks) | [Clock](#clock-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks) | [Power supply](#power-supply-blocks)

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Timing selection](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9bd48c&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [timing](../../navigation/functional_block/configuration/timing/README.md) / [sparkfun](../../navigation/functional_block/configuration/timing/sparkfun/README.md) / [spar_9bd48c](../../navigation/functional_block/configuration/timing/sparkfun/spar_9bd48c/README.md) | SW1 DIP-06 (unmatched) · [R1 16.2k](https://oom.lt/electronic_resistor_0603_16200_ohm) (candidate) · [R2 22k](https://oom.lt/electronic_resistor_0603_22000_ohm) · [R3 93.1k](https://oom.lt/electronic_resistor_0603_93100_ohm) (candidate) · [R4 124k](https://oom.lt/electronic_resistor_0603_124000_ohm) (candidate) · [R5 169K](https://oom.lt/electronic_resistor_0603_169000_ohm) (candidate) · R7   (unmatched) · R8 ~ (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9bd48c&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_9bd48c](../../navigation/functional_block/indicator/status/power/sparkfun/spar_9bd48c/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R6 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · JP2 LED (unmatched) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Tpl5110](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9bd48c&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [timer](../../navigation/functional_block/clock/timer/README.md) / [tpl5110](../../navigation/functional_block/clock/timer/tpl5110/README.md) / [sparkfun](../../navigation/functional_block/clock/timer/tpl5110/sparkfun/README.md) / [spar_9bd48c](../../navigation/functional_block/clock/timer/tpl5110/sparkfun/spar_9bd48c/README.md) | U1 TPL5110 (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9bd48c&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_9bd48c](../../navigation/functional_block/connector/header/sparkfun/spar_9bd48c/README.md) | [J2 CONN_06NO_SILK_NO_POP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B5 · Power](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9bd48c&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [sparkfun](../../navigation/functional_block/connector/power/sparkfun/README.md) / [spar_9bd48c](../../navigation/functional_block/connector/power/sparkfun/spar_9bd48c/README.md) | J1 JST_2MM_MALE (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9bd48c&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_9bd48c](../../navigation/functional_block/input/switch/sparkfun/spar_9bd48c/README.md) | S1 MOMENTARY-SWITCH-SPST-SMD-5.2MM-TALL (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Load switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9bd48c&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [load_switch](../../navigation/functional_block/power_supply/load_switch/README.md) / [sparkfun](../../navigation/functional_block/power_supply/load_switch/sparkfun/README.md) / [spar_9bd48c](../../navigation/functional_block/power_supply/load_switch/sparkfun/spar_9bd48c/README.md) | Q1 1.1A/60V/600mΩ (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J1.2 is VDD and J1.1 ground. Q1 links VDD to VDD_OUT under DRV control. SW1 has six DELAY branches. S1 links DELAY to VDD. DONE is exposed separately.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

7 blocks · 53 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `GND` | return | 12 | B5, B4, B1, B2, B3 | 0.00 |
| `VDD` | supply | 6 | B5, B4, B7, B6, B3 | 31.61 |
| `VDD_OUT` | supply | 3 | B4, B2, B7 | 40.33 |

Copper groups without assigned contact pairs are listed separately in the analysis.

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->
