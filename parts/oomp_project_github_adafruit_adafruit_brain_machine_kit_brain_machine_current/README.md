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

OOMP matched **5 of 17 eligible references (29.4%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 20 other references. The PCB contains 27 footprints. The last render placed 0 component models.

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

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [wearable](../../navigation/board_pattern/wearable/README.md) / [audio](../../navigation/board_pattern/wearable/audio/README.md) / [adafruit](../../navigation/board_pattern/wearable/audio/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Brain Machine modules">](oomp_normalized/presentation/module_square.svg)

[Audio](#audio-blocks) | [Controller](#controller-blocks) | [Analog](#analog-blocks) | [Connector](#connector-blocks) | [Programming](#programming-blocks)

### Audio blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Stereo RC](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bf542b&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [filter](../../navigation/functional_block/audio/filter/README.md) / [adafruit](../../navigation/functional_block/audio/filter/adafruit/README.md) / [adaf_bf542b](../../navigation/functional_block/audio/filter/adafruit/adaf_bf542b/README.md) | R1 1.0k (unmatched) · C1 1.0uF (unmatched) · R2 1.0k (unmatched) · C2 1.0uF (unmatched) · X1 STEREOJACK (unmatched) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · ATTINY25-20P](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bf542b&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [attiny2520](../../navigation/functional_block/controller/microcontroller/attiny2520/README.md) / [adafruit](../../navigation/functional_block/controller/microcontroller/attiny2520/adafruit/README.md) / [adaf_bf542b](../../navigation/functional_block/controller/microcontroller/attiny2520/adafruit/adaf_bf542b/README.md) | IC1 ATTINY25-20P (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bf542b&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_bf542b](../../navigation/functional_block/analog/resistor/adafruit/adaf_bf542b/README.md) | R3 47ohm (unmatched) |
| [B4 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bf542b&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_bf542b_b4](../../navigation/functional_block/analog/resistor/adafruit/adaf_bf542b_b4/README.md) | R4 47ohm (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Ground access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bf542b&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_bf542b](../../navigation/functional_block/connector/header/adafruit/adaf_bf542b/README.md) | [HYPHEN0 ](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B6 · Power rails](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bf542b&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_bf542b_b6](../../navigation/functional_block/connector/header/adafruit/adaf_bf542b_b6/README.md) | [+0 PINHD-1X1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B7 · Ground access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bf542b&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_bf542b_b7](../../navigation/functional_block/connector/header/adafruit/adaf_bf542b_b7/README.md) | -0 PINHD-1X1 (unmatched) |
| [B8 · Left light drive](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bf542b&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_bf542b_b8](../../navigation/functional_block/connector/header/adafruit/adaf_bf542b_b8/README.md) | [L+0 PINHD-1X1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B9 · Ground access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bf542b&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_bf542b_b9](../../navigation/functional_block/connector/header/adafruit/adaf_bf542b_b9/README.md) | [L-0 PINHD-1X1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B10 · Right light drive](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bf542b&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_bf542b_b10](../../navigation/functional_block/connector/header/adafruit/adaf_bf542b_b10/README.md) | R+0 PINHD-1X1 (unmatched) |
| [B11 · Ground access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bf542b&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_bf542b_b11](../../navigation/functional_block/connector/header/adafruit/adaf_bf542b_b11/README.md) | R-0 PINHD-1X1 (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Isp](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bf542b&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [isp](../../navigation/functional_block/programming/isp/README.md) / [adafruit](../../navigation/functional_block/programming/isp/adafruit/README.md) / [adaf_bf542b](../../navigation/functional_block/programming/isp/adafruit/adaf_bf542b/README.md) | ISP0 AVRISP-6 (unmatched) |
| [B13 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bf542b&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [adafruit](../../navigation/functional_block/programming/reset/adafruit/README.md) / [adaf_bf542b](../../navigation/functional_block/programming/reset/adafruit/adaf_bf542b/README.md) | ON/OFF0 10-XX (unmatched) |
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
