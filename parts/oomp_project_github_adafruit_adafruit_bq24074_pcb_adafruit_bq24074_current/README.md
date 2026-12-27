# Adafruit_BQ24074

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_bq24074_pcb_adafruit_bq24074_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_bq24074_pcb_adafruit_bq24074_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **27 of 35 eligible references (77.1%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 50 other references. The PCB contains 46 footprints. The last render placed 21 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C5, C6, C9 | 7 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D3 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP2, JP4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_11_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R9 | 2 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R7, R8, R10, R11 | 5 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4, R6 | 2 | [`electronic_resistor_0603_5100_ohm`](https://oom.lt/electronic_resistor_0603_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5 | 1 | [`electronic_resistor_0603_2000_ohm`](https://oom.lt/electronic_resistor_0603_2000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$3, U$4, U$11, U$12 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BATT0 | JST 2PH | JST-PH-2-SMT-RA | No supported OOMP component family could be inferred. |
| D2 | SK34A | SMADIODE | Component family was inferred, but package size was not. |
| D4 | SK34A | SMADIODE | Component family was inferred, but package size was not. |
| R3 | 590 | 0603-NO | The exact normalized component is not present in the OOMP parts directory. |
| SYSOUT0 | JST 2PH | JST-PH-2-SMT-RA | No supported OOMP component family could be inferred. |
| X2 | USB Type C | USB_C_CUSB31-CFM2AX-01-X | Component family was inferred, but package size was not. |
| X3 | 2.1mm DC | DCJACK_2MM_SMT | No supported OOMP component family could be inferred. |
| X4 | BQ24074 | QFN16_3MM | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **431 DRC violations** (111 errors and 320 warnings) and **64 unconnected items**. 10 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-BQ24074-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0edc6b) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_bq24074_pcb_adafruit_bq24074_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [battery](../../navigation/board_pattern/battery/README.md) / [charger](../../navigation/board_pattern/battery/charger/README.md) / [adafruit](../../navigation/board_pattern/battery/charger/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit BQ24074 modules">](oomp_normalized/presentation/module_square.svg)

[Battery](#battery-blocks) | [Power supply](#power-supply-blocks) | [Configuration](#configuration-blocks) | [Indicator](#indicator-blocks) | [Communication](#communication-blocks) | [Connector](#connector-blocks)

### Battery blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Battery charger](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0edc6b&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [bq24074](../../navigation/functional_block/battery/charger/bq24074/README.md) / [adafruit](../../navigation/functional_block/battery/charger/bq24074/adafruit/README.md) / [adaf_0edc6b](../../navigation/functional_block/battery/charger/bq24074/adafruit/adaf_0edc6b/README.md) | X4 BQ24074 (unmatched) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C9 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C5 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C6 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C4 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B3 · Charge programming](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0edc6b&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charge_program](../../navigation/functional_block/battery/charge_program/README.md) / [adafruit](../../navigation/functional_block/battery/charge_program/adafruit/README.md) / [adaf_0edc6b](../../navigation/functional_block/battery/charge_program/adafruit/adaf_0edc6b/README.md) | [R5 2K](https://oom.lt/electronic_resistor_0603_2000_ohm) · UNK0.5A0 SOLDERJUMPER (unmatched) · [R9 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · UNK1A0 SOLDERJUMPERCLOSED (unmatched) · [R3 590](https://oom.lt/electronic_resistor_0603_590_ohm) (candidate) · UNK1.5A0 SOLDERJUMPER (unmatched) |
| [B4 · Thermal input](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0edc6b&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [temperature_sense](../../navigation/functional_block/battery/temperature_sense/README.md) / [adafruit](../../navigation/functional_block/battery/temperature_sense/adafruit/README.md) / [adaf_0edc6b](../../navigation/functional_block/battery/temperature_sense/adafruit/adaf_0edc6b/README.md) | [R10 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · THERM0 SOLDERJUMPERCLOSED (unmatched) |
| [B8 · Input limit](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0edc6b&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [input_limit](../../navigation/functional_block/battery/input_limit/README.md) / [adafruit](../../navigation/functional_block/battery/input_limit/adafruit/README.md) / [adaf_0edc6b](../../navigation/functional_block/battery/input_limit/adafruit/adaf_0edc6b/README.md) | [R1 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B9 · Termination](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0edc6b&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [termination](../../navigation/functional_block/battery/termination/README.md) / [adafruit](../../navigation/functional_block/battery/termination/adafruit/README.md) / [adaf_0edc6b](../../navigation/functional_block/battery/termination/adafruit/adaf_0edc6b/README.md) | [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · USB and jack](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0edc6b&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [diode_or](../../navigation/functional_block/power_supply/diode_or/README.md) / [adafruit](../../navigation/functional_block/power_supply/diode_or/adafruit/README.md) / [adaf_0edc6b](../../navigation/functional_block/power_supply/diode_or/adafruit/adaf_0edc6b/README.md) | D2 SK34A (unmatched) · D4 SK34A (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · EN selection](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0edc6b&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [mode](../../navigation/functional_block/configuration/mode/README.md) / [adafruit](../../navigation/functional_block/configuration/mode/adafruit/README.md) / [adaf_0edc6b](../../navigation/functional_block/configuration/mode/adafruit/adaf_0edc6b/README.md) | SJ2 SOLDERJUMPER_2WAY (unmatched) · SJ1 SOLDERJUMPER_2WAY (unmatched) |
| [B12 · Enable bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0edc6b&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [enable_bias](../../navigation/functional_block/configuration/enable_bias/README.md) / [adafruit](../../navigation/functional_block/configuration/enable_bias/adafruit/README.md) / [adaf_0edc6b](../../navigation/functional_block/configuration/enable_bias/adafruit/adaf_0edc6b/README.md) | [R8 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Power good](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0edc6b&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power_good](../../navigation/functional_block/indicator/status/power_good/README.md) / [adafruit](../../navigation/functional_block/indicator/status/power_good/adafruit/README.md) / [adaf_0edc6b](../../navigation/functional_block/indicator/status/power_good/adafruit/adaf_0edc6b/README.md) | [D1 GREEN](https://oom.lt/electronic_led_0603_green) · [R11 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B7 · Charge status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0edc6b&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [charge](../../navigation/functional_block/indicator/status/charge/README.md) / [adafruit](../../navigation/functional_block/indicator/status/charge/adafruit/README.md) / [adaf_0edc6b](../../navigation/functional_block/indicator/status/charge/adafruit/adaf_0edc6b/README.md) | [D3 RED](https://oom.lt/electronic_led_0603_red) · [R7 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Cc pulldown](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0edc6b&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [cc_pulldown](../../navigation/functional_block/communication/usb/cc_pulldown/README.md) / [adafruit](../../navigation/functional_block/communication/usb/cc_pulldown/adafruit/README.md) / [adaf_86e26b](../../navigation/functional_block/communication/usb/cc_pulldown/adafruit/adaf_86e26b/README.md) | [R4 5.1K](https://oom.lt/electronic_resistor_0603_5100_ohm) |
| [B11 · Cc pulldown](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0edc6b&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [cc_pulldown](../../navigation/functional_block/communication/usb/cc_pulldown/README.md) / [adafruit](../../navigation/functional_block/communication/usb/cc_pulldown/adafruit/README.md) / [adaf_86e26b_b2](../../navigation/functional_block/communication/usb/cc_pulldown/adafruit/adaf_86e26b_b2/README.md) | [R6 5.1K](https://oom.lt/electronic_resistor_0603_5100_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Battery](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0edc6b&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [adafruit](../../navigation/functional_block/connector/battery/adafruit/README.md) / [adaf_0edc6b](../../navigation/functional_block/connector/battery/adafruit/adaf_0edc6b/README.md) | BATT0 JST 2PH (unmatched) |
| [B14 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0edc6b&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_0edc6b](../../navigation/functional_block/connector/header/adafruit/adaf_0edc6b/README.md) | [JP2 HEADER-1X1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B15 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0edc6b&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_0edc6b_b15](../../navigation/functional_block/connector/header/adafruit/adaf_0edc6b_b15/README.md) | [JP4 HEADER-1X1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B16 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0edc6b&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_0edc6b_b16](../../navigation/functional_block/connector/header/adafruit/adaf_0edc6b_b16/README.md) | [JP3 HEADER-1X1176MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) |
| [B17 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0edc6b&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_5be84f_b11](../../navigation/functional_block/connector/header/adafruit/adaf_5be84f_b11/README.md) | [JP1 HEADER-1X2ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B18 · Power](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0edc6b&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [adafruit](../../navigation/functional_block/connector/power/adafruit/README.md) / [adaf_0edc6b](../../navigation/functional_block/connector/power/adafruit/adaf_0edc6b/README.md) | X3 2.1mm DC (unmatched) |
| [B19 · Power](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0edc6b&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [adafruit](../../navigation/functional_block/connector/power/adafruit/README.md) / [adaf_0edc6b_b19](../../navigation/functional_block/connector/power/adafruit/adaf_0edc6b_b19/README.md) | SYSOUT0 JST 2PH (unmatched) |
| [B20 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0edc6b&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [adafruit](../../navigation/functional_block/connector/usb/adafruit/README.md) / [adaf_0edc6b](../../navigation/functional_block/connector/usb/adafruit/adaf_0edc6b/README.md) | [X2 USB Type C](https://oom.lt/electronic_connector_usb_c_surface_mount_16_pin) (candidate) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

BATT0 pad 1 is VLIPO and SYSOUT0 pad 1 is OUT. D2 and D4 join at VBUS. R11 reaches PGOOD and R7 reaches CHG. Original current-link names map to UNK aliases.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

20 blocks · 110 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `EN1` | control | 2 | B5, B1 | 4.77 |
| `EN2` | control | 2 | B5, B1 | 5.14 |
| `GND` | return | 31 | B13, B1, B14, B16, B8, B9, B10, B11, B12, B4, B5, B19, B3, B20, B18 | 11.81 |
| `ILIM` | control | 2 | B8, B1 | 2.79 |
| `ISET` | control | 5 | B16, B3, B1 | 16.84 |
| `THERM` | control | 3 | B16, B4, B1 | 20.86 |
| `VBUS` | supply | 7 | B1, B2, B16, B15 | 34.96 |
| `VLIPO` | supply | 6 | B13, B1, B16 | 14.02 |
| `VUSB` | supply | 3 | B2, B20 | 11.61 |
| `~{CE}` | control | 3 | B16, B12, B1 | 18.23 |
| `~{CHG}` | control | 3 | B16, B7, B1 | 22.33 |
| `~{PGOOD}` | control | 3 | B16, B6, B1 | 21.22 |

Copper groups without assigned contact pairs are listed separately in the analysis.

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->
