# pcb/tvbgone3

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_tv_b_gone_kit_tv_b_gone_3_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_tv_b_gone_kit_tv_b_gone_3_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **3 of 23 eligible references (13.0%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 22 other references. The PCB contains 23 footprints. The last render placed 0 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| +0, HYPHEN0 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| -0 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | no footprint |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 0.1uF | C025-025X050 | Component family was inferred, but package size was not. |
| C2 | 100uF | E2,5-5 | Component family was inferred, but package size was not. |
| IC1 | ATTINY85V-10P | DIL08 | No supported OOMP component family could be inferred. |
| ICSP0 | PINHD-2X3THM | ISP6 | No supported OOMP component family could be inferred. |
| LED1 | LED | 5MM-SIDE | Component family was inferred, but package size was not. |
| LED2 | LED | 5MM-SIDE | Component family was inferred, but package size was not. |
| LED3 | LED | 5MM-SIDE | Component family was inferred, but package size was not. |
| LED4 | LED | 5MM-SIDE | Component family was inferred, but package size was not. |
| LED5 | RED | LED3MM | Component family was inferred, but package size was not. |
| Q1 | 2N3904 | TO92-EZ | Component family was inferred, but package size was not. |
| Q2 | 2N3904 | TO92-EZ | Component family was inferred, but package size was not. |
| Q3 | 2N3904 | TO92-EZ | Component family was inferred, but package size was not. |
| Q4 | 2N3904 | TO92-EZ | Component family was inferred, but package size was not. |
| Q5 | MPS2907A | TO92-CBE | Component family was inferred, but package size was not. |
| R1 | 1.0 K | 0207_10 | Component family was inferred, but package size was not. |
| R2 | 10K (opt) | 0207_10 | Component family was inferred, but package size was not. |
| R3 | 10K | 0207_10 | Component family was inferred, but package size was not. |
| R5 | 1K | 0207_10 | Component family was inferred, but package size was not. |
| S1 | 10-XX | B3F-10XX | No supported OOMP component family could be inferred. |
| XTL1 | 8.0MHz | CERM_OSC | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **140 DRC violations** (76 errors and 64 warnings) and **23 unconnected items**. 19 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/TV-B-Gone-kit)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=99532e) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_tv_b_gone_kit_tv_b_gone_3_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [remote_control](../../navigation/board_pattern/remote_control/README.md) / [infrared](../../navigation/board_pattern/remote_control/infrared/README.md) / [adafruit](../../navigation/board_pattern/remote_control/infrared/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="TV-B-Gone 3 modules">](oomp_normalized/presentation/module_square.svg)

[Drive](#drive-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Analog](#analog-blocks) | [Clock](#clock-blocks) | [Connector](#connector-blocks) | [Power supply](#power-supply-blocks) | [Programming](#programming-blocks)

### Drive blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Four emitters](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=99532e&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [illumination](../../navigation/functional_block/drive/illumination/README.md) / [adafruit](../../navigation/functional_block/drive/illumination/adafruit/README.md) / [adaf_99532e](../../navigation/functional_block/drive/illumination/adafruit/adaf_99532e/README.md) | Q5 MPS2907A (unmatched) · R1 1.0 K (unmatched) · R2 10K (opt) (unmatched) · Q1 2N3904 (unmatched) · LED1 LED (unmatched) · Q2 2N3904 (unmatched) · LED2 LED (unmatched) · Q3 2N3904 (unmatched) · LED3 LED (unmatched) · Q4 2N3904 (unmatched) · LED4 LED (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=99532e&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_99532e](../../navigation/functional_block/indicator/activity/adafruit/adaf_99532e/README.md) | LED5 RED (unmatched) · R5 1K (unmatched) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · ATTINY85V-10P](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=99532e&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [attiny85](../../navigation/functional_block/controller/microcontroller/attiny85/README.md) / [adafruit](../../navigation/functional_block/controller/microcontroller/attiny85/adafruit/README.md) / [adaf_99532e](../../navigation/functional_block/controller/microcontroller/attiny85/adafruit/adaf_99532e/README.md) | IC1 ATTINY85V-10P (unmatched) · C1 0.1uF (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=99532e&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_99532e](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_99532e/README.md) | R3 10K (unmatched) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Resonator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=99532e&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [resonator](../../navigation/functional_block/clock/resonator/README.md) / [adafruit](../../navigation/functional_block/clock/resonator/adafruit/README.md) / [adaf_99532e](../../navigation/functional_block/clock/resonator/adafruit/adaf_99532e/README.md) | XTL1 8.0MHz (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Ground access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=99532e&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_99532e](../../navigation/functional_block/connector/header/adafruit/adaf_99532e/README.md) | [HYPHEN0 ](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B7 · Power rails](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=99532e&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_99532e_b7](../../navigation/functional_block/connector/header/adafruit/adaf_99532e_b7/README.md) | [+0 PINHD-1X1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B8 · Ground access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=99532e&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_99532e_b8](../../navigation/functional_block/connector/header/adafruit/adaf_99532e_b8/README.md) | -0 PINHD-1X1 (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=99532e&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_99532e](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_99532e/README.md) | C2 100uF (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Isp](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=99532e&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [isp](../../navigation/functional_block/programming/isp/README.md) / [adafruit](../../navigation/functional_block/programming/isp/adafruit/README.md) / [adaf_99532e](../../navigation/functional_block/programming/isp/adafruit/adaf_99532e/README.md) | ICSP0 PINHD-2X3THM (unmatched) |
| [B11 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=99532e&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [adafruit](../../navigation/functional_block/programming/reset/adafruit/README.md) / [adaf_99532e](../../navigation/functional_block/programming/reset/adafruit/adaf_99532e/README.md) | S1 10-XX (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

ICSP0 shares MOSI with Q5, SCK with LED5 and MISO with R3. S1 pulls RST low and XTL1 spans both oscillator pins.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

11 blocks · 69 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

missing pad -0.1 | split or absent net GND at -0.1 | terminal difference GND [('-0', '1'), ('HYPHEN0', '1')] | Binary Eagle source. Exported schematic and copper only, original terminal groups unverified. | PCB electrical contacts without schematic membership | Binary Eagle. Verify HYPHEN0 and -0 ground references and original terminal sets.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [HYPHEN0](oomp_normalized/presentation/functional_blocks.html#B6) | Ground access | Connect the common return · Exposes GND |
| [+0](oomp_normalized/presentation/functional_blocks.html#B7) | Power rails | Exposes VCC |
| [-0](oomp_normalized/presentation/functional_blocks.html#B8) | Ground access | Connect the common return · Exposes GND |
<!-- catalogue-blocks:end -->
