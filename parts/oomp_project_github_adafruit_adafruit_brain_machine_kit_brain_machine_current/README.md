# pcb/brain

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_brain_machine_kit_brain_machine_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_brain_machine_kit_brain_machine_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **5 of 17 eligible references (29.4%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 20 other references. The PCB contains 27 footprints. The last render placed 0 component models. Check model coverage for R+0, C2, C1, IC1, R2, R3, L-0, L+0, HYPHEN0, ISP0, R1, R-0, ON/OFF0, X1, +0, R4.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| +0, HYPHEN0, L+0, L-0 | 4 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| -0 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | no footprint |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 1.0uF | E2,5-5 | Component family was inferred, but package size was not. |
| C2 | 1.0uF | E2,5-5 | Component family was inferred, but package size was not. |
| IC1 | ATTINY25-20P | DIL08 | No supported OOMP component family could be inferred. |
| ISP0 | AVRISP-6 | AVRISP | No supported OOMP component family could be inferred. |
| ON/OFF0 | 10-XX | B3F-10XX | No supported OOMP component family could be inferred. |
| R1 | 1.0k | 0207_10 | Component family was inferred, but package size was not. |
| R2 | 1.0k | 0207_10 | Component family was inferred, but package size was not. |
| R3 | 47ohm | 0207_10 | Component family was inferred, but package size was not. |
| R4 | 47ohm | 0207_10 | Component family was inferred, but package size was not. |
| R+0 | PINHD-1X1 | 1X01 | Component family was inferred, but package size was not. |
| R-0 | PINHD-1X1 | 1X01 | Component family was inferred, but package size was not. |
| X1 | STEREOJACK | STX3100 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **64 DRC violations** (32 errors and 32 warnings) and **0 unconnected items**. 12 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit_Brain-Machine-Kit)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bf542b) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_brain_machine_kit_brain_machine_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [wearable](../../navigation/board_pattern/wearable/README.md) / [audio](../../navigation/board_pattern/wearable/audio/README.md) / [example_0001](../board_pattern_wearable_audio/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Brain Machine modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [SPI](../interface_digital_spi/example/example_0339/README.md) |

**Still to verify** · missing pad -0.1 &#124; split or absent net GND at -0.1 &#124; terminal difference GND &#91;('-0', '1'), ('HYPHEN0', '1')&#93; &#124; Binary Eagle source. Exported schematic and copper only, original terminal groups unverified. &#124; PCB electrical contacts without schematic membership &#124; Binary Eagle. Confirm the HYPHEN0 and -0 ground aliases and source topology.

[Filter](#circuit-1) | [Microcontroller](#circuit-2) | [Resistor](#circuit-3) | [Return only header](#circuit-4) | [Power header](#circuit-5) | [Left light drive header](#circuit-6) | [Isp](#circuit-7) | [Reset](#circuit-8)

<a name="circuit-1"></a>
### Filter · R1 · 1.0k

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Filter · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bf542b&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [filter](../../navigation/functional_block/audio/filter/README.md) / [example_0007](../functional_block_audio_filter/example/example_0007/README.md) | R1 1.0k (unmatched) · C1 1.0uF (unmatched) · R2 1.0k (unmatched) · C2 1.0uF (unmatched) · X1 STEREOJACK (unmatched) |

<a name="circuit-2"></a>
### Microcontroller · IC1 · ATTINY25-20P

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Microcontroller · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bf542b&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [attiny2520](../../navigation/functional_block/controller/microcontroller/attiny2520/README.md) / [example_0001](../functional_block_controller_microcontroller_attiny2520/example/example_0001/README.md) | IC1 ATTINY25-20P (unmatched) |

<a name="circuit-3"></a>
### Resistor · 2 × 47ohm

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Resistor · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bf542b&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0286](../functional_block_analog_resistor/example/example_0286/README.md) | R3 47ohm (unmatched) |
| [B4 · Resistor · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bf542b&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0287](../functional_block_analog_resistor/example/example_0287/README.md) | R4 47ohm (unmatched) |

<a name="circuit-4"></a>
### Return only header · 3 × 1 pads · PINHD-1X1

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Return only header · HYPHEN0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bf542b&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0980](../functional_block_connector_header/example/example_0980/README.md)<br>HYPHEN0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [ground](../../navigation/functional_block/connector/ground/README.md) / [header](../../navigation/functional_block/connector/ground/header/README.md) | [HYPHEN0 ](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B7 · Return only header · -0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bf542b&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0984](../functional_block_connector_header/example/example_0984/README.md)<br>-0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [ground](../../navigation/functional_block/connector/ground/README.md) / [header](../../navigation/functional_block/connector/ground/header/README.md) | [-0 PINHD-1X1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B9 · Return only header · L-0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bf542b&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0986](../functional_block_connector_header/example/example_0986/README.md)<br>L-0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [ground](../../navigation/functional_block/connector/ground/README.md) / [header](../../navigation/functional_block/connector/ground/header/README.md) | [L-0 PINHD-1X1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B11 · Return only header · R-0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bf542b&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0982](../functional_block_connector_header/example/example_0982/README.md)<br>R-0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [ground](../../navigation/functional_block/connector/ground/README.md) / [header](../../navigation/functional_block/connector/ground/header/README.md) | R-0 PINHD-1X1 (unmatched) |

<a name="circuit-5"></a>
### Power header · +0 · 1 pads

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Power header · +0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bf542b&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0983](../functional_block_connector_header/example/example_0983/README.md)<br>+0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) | [+0 PINHD-1X1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-6"></a>
### Left light drive header · 2 × 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Left light drive header · L+0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bf542b&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0985](../functional_block_connector_header/example/example_0985/README.md)<br>L+0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) | [L+0 PINHD-1X1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B10 · Right light drive header · R+0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bf542b&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0981](../functional_block_connector_header/example/example_0981/README.md)<br>R+0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) | R+0 PINHD-1X1 (unmatched) |

<a name="circuit-7"></a>
### Isp · ISP0 · AVRISP-6

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Isp · ISP0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bf542b&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [isp](../../navigation/functional_block/programming/isp/README.md) / [example_0005](../functional_block_programming_isp/example/example_0005/README.md) | ISP0 AVRISP-6 (unmatched) |

<a name="circuit-8"></a>
### Reset · ON/OFF0 · 10-XX

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Reset · ON/OFF0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bf542b&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0074](../functional_block_programming_reset/example/example_0074/README.md) | ON/OFF0 10-XX (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

ISP0 exposes programming signals also used by X1 audio and the right eye drive. ON/OFF0 pulls RST to ground.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

13 blocks · 42 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

missing pad -0.1 | split or absent net GND at -0.1 | terminal difference GND [('-0', '1'), ('HYPHEN0', '1')] | Binary Eagle source. Exported schematic and copper only, original terminal groups unverified. | PCB electrical contacts without schematic membership | Binary Eagle. Confirm the HYPHEN0 and -0 ground aliases and source topology.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [HYPHEN0](oomp_normalized/presentation/functional_blocks.html#B5) | Ground access | Connect the common return · Exposes GND |
| [+0](oomp_normalized/presentation/functional_blocks.html#B6) | Power rails | Exposes VCC |
| [-0](oomp_normalized/presentation/functional_blocks.html#B7) | Ground access | Connect the common return · Exposes GND |
| [L+0](oomp_normalized/presentation/functional_blocks.html#B8) | Left light drive | R4 connects the left positive contact to PB3. |
| [L-0](oomp_normalized/presentation/functional_blocks.html#B9) | Ground access | Connect the common return · Exposes GND |
| [R+0](oomp_normalized/presentation/functional_blocks.html#B10) | Right light drive | R3 connects the right positive contact to the SCK line shared with ISP. |
| [R-0](oomp_normalized/presentation/functional_blocks.html#B11) | Ground access | Connect the common return · Exposes GND |
<!-- catalogue-blocks:end -->
