# Adafruit PowerBoost 500 Basic

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_power_boost_500_basic_pcb_adafruit_power_boost_500_basic_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_power_boost_500_basic_pcb_adafruit_power_boost_500_basic_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **13 of 26 eligible references (50.0%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 30 other references. The PCB contains 34 footprints. The last render placed 9 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2 | 1 | [`electronic_capacitor_0805_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C4 | 1 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LBO0 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| PWR0 | 1 | [`electronic_led_0805_green`](https://oom.lt/electronic_led_0805_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R4 | 1 | [`electronic_resistor_0805_200000_ohm`](https://oom.lt/electronic_resistor_0805_200000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5, R20 | 2 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R9, R11 | 2 | [`electronic_resistor_0805_75000_ohm`](https://oom.lt/electronic_resistor_0805_75000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$10, U$12 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| B1 | 1.8-5V | JSTPH2 | No supported OOMP component family could be inferred. |
| C5 | 100uF/6V | EIA3528-21_B-R | Component family was inferred, but package size was not. |
| CN1 | USBA_FEMALE | USB_HOST-PTH | Component family was inferred, but package size was not. |
| L1 | VLC5045-6.8uH | INDUCTOR_5X5MM_TDK_VLC5045 | No supported OOMP component family could be inferred. |
| Q1 | MMUN2133LT1G | SC59-BEC | Component family was inferred, but package size was not. |
| R1 | 1.87Mohm | 0805-NO | The exact normalized component is not present in the OOMP parts directory. |
| R2 | 340K | 0805-NO | The exact normalized component is not present in the OOMP parts directory. |
| R3 | 1.87Mohm | 0805-NO | The exact normalized component is not present in the OOMP parts directory. |
| R10 | 49.9K 1% | 0805-NO | The exact normalized component is not present in the OOMP parts directory. |
| R12 | 49.9K 1% | 0805-NO | The exact normalized component is not present in the OOMP parts directory. |
| R13 | 340K | 0805-NO | The exact normalized component is not present in the OOMP parts directory. |
| U1 | TPS61090RSAR | PVQFN-16 | No supported OOMP component family could be inferred. |
| X1 | TERMBLOCK_1X2 | TERMBLOCK_1X2-3.5MM | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **105 DRC violations** (19 errors and 86 warnings) and **29 unconnected items**. 15 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-PowerBoost-500-Basic-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a88429) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_power_boost_500_basic_pcb_adafruit_power_boost_500_basic_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [power_converter](../../navigation/board_pattern/power_converter/README.md) / [boost](../../navigation/board_pattern/power_converter/boost/README.md) / [adafruit](../../navigation/board_pattern/power_converter/boost/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Power Boost 500 Basic modules">](oomp_normalized/presentation/module_square.svg)

[Power supply](#power-supply-blocks) | [Battery](#battery-blocks) | [Indicator](#indicator-blocks) | [Communication](#communication-blocks) | [Connector](#connector-blocks)

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · TPS61090](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a88429&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [boost](../../navigation/functional_block/power_supply/switching_converter/boost/README.md) / [tps61090](../../navigation/functional_block/power_supply/switching_converter/boost/tps61090/README.md) / [adafruit](../../navigation/functional_block/power_supply/switching_converter/boost/tps61090/adafruit/README.md) / [adaf_a88429](../../navigation/functional_block/power_supply/switching_converter/boost/tps61090/adafruit/adaf_a88429/README.md) | U1 TPS61090RSAR (unmatched) · L1 VLC5045-6.8uH (unmatched) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) · [C2 2.2uF](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad) · C5 100uF/6V (unmatched) |
| [B2 · Feedback](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a88429&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [feedback](../../navigation/functional_block/power_supply/feedback/README.md) / [divider](../../navigation/functional_block/power_supply/feedback/divider/README.md) / [adafruit](../../navigation/functional_block/power_supply/feedback/divider/adafruit/README.md) / [adaf_a88429](../../navigation/functional_block/power_supply/feedback/divider/adafruit/adaf_a88429/README.md) | [R3 1.87Mohm](https://oom.lt/electronic_resistor_0805_1870000_ohm) (candidate) · [R4 200K](https://oom.lt/electronic_resistor_0805_200000_ohm) |
| [B11 · Enable](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a88429&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [enable](../../navigation/functional_block/power_supply/enable/README.md) / [adafruit](../../navigation/functional_block/power_supply/enable/adafruit/README.md) / [adaf_a88429](../../navigation/functional_block/power_supply/enable/adafruit/adaf_a88429/README.md) | [R13 340K](https://oom.lt/electronic_resistor_0805_340000_ohm) (candidate) |

### Battery blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · LBI divider](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a88429&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [voltage_sense](../../navigation/functional_block/battery/voltage_sense/README.md) / [adafruit](../../navigation/functional_block/battery/voltage_sense/adafruit/README.md) / [adaf_a88429](../../navigation/functional_block/battery/voltage_sense/adafruit/adaf_a88429/README.md) | [R1 1.87Mohm](https://oom.lt/electronic_resistor_0805_1870000_ohm) (candidate) · [R2 340K](https://oom.lt/electronic_resistor_0805_340000_ohm) (candidate) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Low battery](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a88429&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [low_battery](../../navigation/functional_block/indicator/status/low_battery/README.md) / [adafruit](../../navigation/functional_block/indicator/status/low_battery/adafruit/README.md) / [adaf_a88429](../../navigation/functional_block/indicator/status/low_battery/adafruit/adaf_a88429/README.md) | Q1 MMUN2133LT1G (unmatched) · [LBO0 RED](https://oom.lt/electronic_led_0805_red) · [R20 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |
| [B6 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a88429&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [adafruit](../../navigation/functional_block/indicator/status/power/adafruit/README.md) / [adaf_a88429](../../navigation/functional_block/indicator/status/power/adafruit/adaf_a88429/README.md) | [PWR0 GREEN](https://oom.lt/electronic_led_0805_green) · [R5 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · USB data bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a88429&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [data_bias](../../navigation/functional_block/communication/usb/data_bias/README.md) / [adafruit](../../navigation/functional_block/communication/usb/data_bias/adafruit/README.md) / [adaf_a88429](../../navigation/functional_block/communication/usb/data_bias/adafruit/adaf_a88429/README.md) | [R11 75K 1%](https://oom.lt/electronic_resistor_0805_75000_ohm) · [R12 49.9K 1%](https://oom.lt/electronic_resistor_0805_49900_ohm) (candidate) · [R9 75K 1%](https://oom.lt/electronic_resistor_0805_75000_ohm) · [R10 49.9K 1%](https://oom.lt/electronic_resistor_0805_49900_ohm) (candidate) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Battery](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a88429&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [adafruit](../../navigation/functional_block/connector/battery/adafruit/README.md) / [adaf_a88429](../../navigation/functional_block/connector/battery/adafruit/adaf_a88429/README.md) | B1 1.8-5V (unmatched) |
| [B8 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a88429&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_a88429](../../navigation/functional_block/connector/header/adafruit/adaf_a88429/README.md) | [JP1 PINHD-1X6CB](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B9 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a88429&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [adafruit](../../navigation/functional_block/connector/terminal/adafruit/README.md) / [adaf_a88429](../../navigation/functional_block/connector/terminal/adafruit/adaf_a88429/README.md) | X1 TERMBLOCK_1X2 (unmatched) |
| [B10 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a88429&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [adafruit](../../navigation/functional_block/connector/usb/adafruit/README.md) / [adaf_a88429](../../navigation/functional_block/connector/usb/adafruit/adaf_a88429/README.md) | CN1 USBA_FEMALE (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

B1.2 feeds VBAT and B1.1 is GND. R13 biases ENABLE. LBI and FB have separate dividers. Q1 takes LBO at its base. The 5.0V net and 5.2V board text differ.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

11 blocks · 74 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Verify Q1 MMUN2133LT1G against MUN2114T1 and R3 marked 1.87M against the 1.85M note.

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `5.0V` | supply | 12 | B1, B10, B8, B6, B2, B5, B9 | 36.21 |
| `ENABLE` | control | 3 | B8, B11, B1 | 25.08 |
| `GND` | return | 26 | B7, B1, B10, B8, B4, B3, B2, B6, B5, B9 | 31.75 |
| `LBO` | control | 3 | B8, B4, B1 | 26.97 |
| `Net-(L1-2)` | switch_node | 3 | B1 | 0.00 |
| `Net-(U1-FB)` | feedback | 3 | B2, B1 | 5.39 |
| `Net-(U1-LBI)` | control | 3 | B3, B1 | 5.66 |
| `VBAT` | supply | 9 | B7, B1, B8, B4, B3, B11 | 29.64 |

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->
