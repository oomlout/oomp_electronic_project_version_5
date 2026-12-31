# pcb/tvbgone3

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_tv_b_gone_kit_tv_b_gone_3_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_tv_b_gone_kit_tv_b_gone_3_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **3 of 23 eligible references (13.0%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 22 other references. The PCB contains 23 footprints. The last render placed 0 component models. Check model coverage for IC1, R2, HYPHEN0, Q2, Q1, LED5, Q3, +0, R1, Q4, LED4, LED1, ICSP0, S1, C2, R3, LED2, Q5, R5, LED3, C1.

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
| XTL1 | 8.0MHz | CERM_OSC | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **140 DRC violations** (76 errors and 64 warnings) and **23 unconnected items**. 19 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/TV-B-Gone-kit)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=99532e) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_tv_b_gone_kit_tv_b_gone_3_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [infrared](../../navigation/board_pattern/interface/infrared/README.md) / [example_0005](../board_pattern_interface_infrared/example/example_0005/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="TV-B-Gone 3 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [SPI](../interface_digital_spi/example/example_0265/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0496/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0555/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0555/README.md) |

**Still to verify** · missing pad -0.1 &#124; split or absent net GND at -0.1 &#124; terminal difference GND &#91;('-0', '1'), ('HYPHEN0', '1')&#93; &#124; Binary Eagle source. Exported schematic and copper only, original terminal groups unverified. &#124; PCB electrical contacts without schematic membership &#124; Binary Eagle. Verify HYPHEN0 and -0 ground references and original terminal sets.

[Illumination](#circuit-1) | [Activity](#circuit-2) | [Microcontroller](#circuit-3) | [Rail bias](#circuit-4) | [Resonator](#circuit-5) | [Return only header](#circuit-6) | [Power header](#circuit-7) | [VCC rail bypass](#circuit-8) | [Isp](#circuit-9) | [Reset](#circuit-10)

<a name="circuit-1"></a>
### Illumination · Q5 · MPS2907A

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Illumination · Q5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=99532e&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [illumination](../../navigation/functional_block/drive/illumination/README.md) / [example_0001](../functional_block_drive_illumination/example/example_0001/README.md) | Q5 MPS2907A (unmatched) · R1 1.0 K (unmatched) · R2 10K (opt) (unmatched) · Q1 2N3904 (unmatched) · LED1 LED (unmatched) · Q2 2N3904 (unmatched) · LED2 LED (unmatched) · Q3 2N3904 (unmatched) · LED3 LED (unmatched) · Q4 2N3904 (unmatched) · LED4 LED (unmatched) |

<a name="circuit-2"></a>
### Activity · LED5 · RED

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Activity · LED5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=99532e&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0219](../functional_block_indicator_activity/example/example_0219/README.md) | LED5 RED (unmatched) · R5 1K (unmatched) |

<a name="circuit-3"></a>
### Microcontroller · IC1 · ATTINY85V-10P

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Microcontroller · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=99532e&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [attiny85](../../navigation/functional_block/controller/microcontroller/attiny85/README.md) / [example_0003](../functional_block_controller_microcontroller_attiny85/example/example_0003/README.md)<br>↳ Local bypass · C1 0.1uF · VCC to GND | IC1 ATTINY85V-10P (unmatched) · C1 0.1uF (unmatched) |

<a name="circuit-4"></a>
### Rail bias · R3 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Rail bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=99532e&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0436](../functional_block_analog_rail_bias/example/example_0436/README.md) | R3 10K (unmatched) |

<a name="circuit-5"></a>
### Resonator · XTL1 · 8.0MHz

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Resonator · XTL1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=99532e&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [resonator](../../navigation/functional_block/clock/resonator/README.md) / [example_0009](../functional_block_clock_resonator/example/example_0009/README.md) | XTL1 8.0MHz (unmatched) |

<a name="circuit-6"></a>
### Return only header · 1 pads · PINHD-1X1

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Return only header · HYPHEN0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=99532e&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0746](../functional_block_connector_header/example/example_0746/README.md)<br>HYPHEN0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [ground](../../navigation/functional_block/connector/ground/README.md) / [header](../../navigation/functional_block/connector/ground/header/README.md) | [HYPHEN0 ](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B8 · Return only header · -0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=99532e&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0748](../functional_block_connector_header/example/example_0748/README.md)<br>-0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [ground](../../navigation/functional_block/connector/ground/README.md) / [header](../../navigation/functional_block/connector/ground/header/README.md) | [-0 PINHD-1X1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-7"></a>
### Power header · +0 · 1 pads

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Power header · +0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=99532e&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0747](../functional_block_connector_header/example/example_0747/README.md)<br>+0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) | [+0 PINHD-1X1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-8"></a>
### VCC rail bypass · C2 · 100uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B9 · VCC rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=99532e&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0547](../functional_block_power_supply_bypass/example/example_0547/README.md) | C2 100uF (unmatched) |

<a name="circuit-9"></a>
### Isp · ICSP0 · PINHD-2X3THM

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Isp · ICSP0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=99532e&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [isp](../../navigation/functional_block/programming/isp/README.md) / [example_0002](../functional_block_programming_isp/example/example_0002/README.md) | ICSP0 PINHD-2X3THM (unmatched) |

<a name="circuit-10"></a>
### Reset · S1 · 10-XX

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Reset · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=99532e&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0057](../functional_block_programming_reset/example/example_0057/README.md) | S1 10-XX (unmatched) |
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
