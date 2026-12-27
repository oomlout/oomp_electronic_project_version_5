# Adafruit 1.8 TFTshield

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_1_8_tft_shield_pcb_adafruit_1_8_tftshield_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_1_8_tft_shield_pcb_adafruit_1_8_tftshield_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **19 of 27 eligible references (70.4%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 32 other references. The PCB contains 31 footprints. The last render placed 17 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| ANALOGS0, POWER0 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| BACKLITE0, NAV0 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| C1, C2 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3, C4 | 2 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| DIGITALS0, DIGITALS2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R7 | 2 | [`electronic_resistor_0805_22_ohm`](https://oom.lt/electronic_resistor_0805_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R3, R8, R9 | 4 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4 | 1 | [`electronic_resistor_0805_470_ohm`](https://oom.lt/electronic_resistor_0805_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5 | 1 | [`electronic_resistor_0805_220_ohm`](https://oom.lt/electronic_resistor_0805_220_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R6 | 1 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BTN1 | SWITCH_4WAY_TPA511GLFS | SWITCH_4WAY_TPA511GLFS | No supported OOMP component family could be inferred. |
| IC1 | 4050D | SO16 | No supported OOMP component family could be inferred. |
| IC2 | RT9193-33GB | SOT23-5L | No supported OOMP component family could be inferred. |
| Q1 | 2N2222 | SOT23-BEC | Component family was inferred, but package size was not. |
| U$1 | JD-T1800 | JD-T1800 | No supported OOMP component family could be inferred. |
| U$2 | ARDUINOUNO | ARDUINO | No supported OOMP component family could be inferred. |
| U$3 | MICROSD | MICROSD | No supported OOMP component family could be inferred. |
| U$4 | EVQQ2 | EVQ-Q2 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **190 DRC violations** (3 errors and 187 warnings) and **27 unconnected items**. 8 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-1.8-TFT-Shield-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c4e37d) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_1_8_tft_shield_pcb_adafruit_1_8_tftshield_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display_shield](../../navigation/board_pattern/display_shield/README.md) / [spi](../../navigation/board_pattern/display_shield/spi/README.md) / [adafruit](../../navigation/board_pattern/display_shield/spi/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit 1.8 TFTshield modules">](oomp_normalized/presentation/module_square.svg)

[Drive](#drive-blocks) | [Input](#input-blocks) | [Display](#display-blocks) | [Power supply](#power-supply-blocks) | [Connector](#connector-blocks) | [Level translation](#level-translation-blocks) | [Memory](#memory-blocks)

### Drive blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Backlight switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c4e37d&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [backlight](../../navigation/functional_block/drive/backlight/README.md) / [adafruit](../../navigation/functional_block/drive/backlight/adafruit/README.md) / [adaf_c4e37d](../../navigation/functional_block/drive/backlight/adafruit/adaf_c4e37d/README.md) | Q1 2N2222 (unmatched) · [R1 22 ohm](https://oom.lt/electronic_resistor_0805_22_ohm) · [R2 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) · [R9 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Navigation ladder](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c4e37d&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [joystick](../../navigation/functional_block/input/joystick/README.md) / [adafruit](../../navigation/functional_block/input/joystick/adafruit/README.md) / [adaf_c4e37d](../../navigation/functional_block/input/joystick/adafruit/adaf_c4e37d/README.md) | BTN1 SWITCH_4WAY_TPA511GLFS (unmatched) · [R3 1.0K](https://oom.lt/electronic_resistor_0805_1000_ohm) · [R4 470 ohm](https://oom.lt/electronic_resistor_0805_470_ohm) · [R5 220 ohm](https://oom.lt/electronic_resistor_0805_220_ohm) · [R6 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) · [R7 22 ohm](https://oom.lt/electronic_resistor_0805_22_ohm) · [R8 1Kohm](https://oom.lt/electronic_resistor_0805_1000_ohm) |
| [B12 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c4e37d&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_c4e37d](../../navigation/functional_block/input/switch/adafruit/adaf_c4e37d/README.md) | U$4 EVQQ2 (unmatched) |

### Display blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · JD-T1800](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c4e37d&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [tft](../../navigation/functional_block/display/panel/tft/README.md) / [adafruit](../../navigation/functional_block/display/panel/tft/adafruit/README.md) / [adaf_c4e37d](../../navigation/functional_block/display/panel/tft/adafruit/adaf_c4e37d/README.md) | U$1 JD-T1800 (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · RT9193-33GB](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c4e37d&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [rt9193](../../navigation/functional_block/power_supply/linear_regulator/rt9193/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/rt9193/adafruit/README.md) / [adaf_c4e37d](../../navigation/functional_block/power_supply/linear_regulator/rt9193/adafruit/adaf_c4e37d/README.md) | IC2 RT9193-33GB (unmatched) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B15 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c4e37d&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_75c7ec_b11](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_75c7ec_b11/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B16 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c4e37d&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_75c7ec_b11](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_75c7ec_b11/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Arduino](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c4e37d&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino](../../navigation/functional_block/connector/arduino/README.md) / [adafruit](../../navigation/functional_block/connector/arduino/adafruit/README.md) / [adaf_c4e37d](../../navigation/functional_block/connector/arduino/adafruit/adaf_c4e37d/README.md) | U$2 ARDUINOUNO (unmatched) |
| [B6 · Backlight control](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c4e37d&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_c4e37d](../../navigation/functional_block/connector/header/adafruit/adaf_c4e37d/README.md) | [BACKLITE0 PINHD-1X1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B7 · Navigation sense](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c4e37d&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_c4e37d_b7](../../navigation/functional_block/connector/header/adafruit/adaf_c4e37d_b7/README.md) | [NAV0 PINHD-1X1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B8 · Navigation sense](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c4e37d&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_c4e37d_b8](../../navigation/functional_block/connector/header/adafruit/adaf_c4e37d_b8/README.md) | [ANALOGS0 PINHD-1X6CB](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B9 · Host power and reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c4e37d&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_c4e37d_b9](../../navigation/functional_block/connector/header/adafruit/adaf_c4e37d_b9/README.md) | [POWER0 PINHD-1X6CB](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B10 · Digital and card select](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c4e37d&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_c4e37d_b10](../../navigation/functional_block/connector/header/adafruit/adaf_c4e37d_b10/README.md) | [DIGITALS0 PINHD-1X8CLEANBIG](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B11 · Display and card SPI](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c4e37d&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_c4e37d_b11](../../navigation/functional_block/connector/header/adafruit/adaf_c4e37d_b11/README.md) | [DIGITALS2 PINHD-1X8CLEANBIG](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B13 · 4050](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c4e37d&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [4050](../../navigation/functional_block/level_translation/integrated/4050/README.md) / [adafruit](../../navigation/functional_block/level_translation/integrated/4050/adafruit/README.md) / [adaf_c4e37d](../../navigation/functional_block/level_translation/integrated/4050/adafruit/adaf_c4e37d/README.md) | IC1 4050D (unmatched) |

### Memory blocks

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Removable](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c4e37d&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [adafruit](../../navigation/functional_block/memory/removable/adafruit/README.md) / [adaf_f23141](../../navigation/functional_block/memory/removable/adafruit/adaf_f23141/README.md) | U$3 MICROSD (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

RT9193 vs LP298XS needs confirmation. The card and panel share MOSI and SCK. BTN1 feeds ANALOGS0.3.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

16 blocks · 141 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U$2](oomp_normalized/presentation/functional_blocks.html#B5) | Arduino display and card SPI | Shared clock and data accompany independent CARDCS_5V and TFTCS_5V selects. |
| [BACKLITE0](oomp_normalized/presentation/functional_blocks.html#B6) | Backlight control | R9 biases the R2 path to Q1. |
| [NAV0](oomp_normalized/presentation/functional_blocks.html#B7) | Navigation sense | NAV0 and ANALOGS0 pin 3 meet the BTN1 resistor ladder. |
| [ANALOGS0](oomp_normalized/presentation/functional_blocks.html#B8) | Navigation sense | NAV0 and ANALOGS0 pin 3 meet the BTN1 resistor ladder. |
| [POWER0](oomp_normalized/presentation/functional_blocks.html#B9) | Host power and reset | +5V feeds IC2. RESET_5V reaches the switch and buffer. |
| [DIGITALS0](oomp_normalized/presentation/functional_blocks.html#B10) | Digital and card select | CARDCS_5V reaches IC1 alongside the host digital contacts. |
| [DIGITALS2](oomp_normalized/presentation/functional_blocks.html#B11) | Display and card SPI | Clock and MOSI reach IC1. MISO returns from the card. TFTCS_5V and TFTDC_5V control the panel. |
<!-- catalogue-blocks:end -->
