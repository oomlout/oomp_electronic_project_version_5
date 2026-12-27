# Adafruit ESP32 Huzzah Breakout

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_esp32_huzzah_breakout_pcb_adafruit_esp32_huzzah_breakout_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_esp32_huzzah_breakout_pcb_adafruit_esp32_huzzah_breakout_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **16 of 22 eligible references (72.7%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 29 other references. The PCB contains 28 footprints. The last render placed 11 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4 | 4 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C5 | 1 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1, D2 | 2 | [`electronic_diode_switching_sod_323_onsemi_1n4148ws`](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| D3 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP2, JP5 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_15_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_15_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U1 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$15, U$16 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D5 | MBR120 | SOD-123 | Component family was inferred, but package size was not. |
| D6 | MBR120 | SOD-123 | Component family was inferred, but package size was not. |
| SW1 | KMR2 | BTN_KMR2_4.6X2.8 | No supported OOMP component family could be inferred. |
| SW2 | KMR2 | BTN_KMR2_4.6X2.8 | No supported OOMP component family could be inferred. |
| X1 | ESP32_WROOM32 | WROOM32 | No supported OOMP component family could be inferred. |
| X2 | JSTPH | JSTPH2 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **341 DRC violations** (33 errors and 308 warnings) and **66 unconnected items**. 8 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-ESP32-HUZZAH-Breakout-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9f97d4) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_esp32_huzzah_breakout_pcb_adafruit_esp32_huzzah_breakout_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [esp32](../../navigation/board_pattern/mcu_breakout/esp32/README.md) / [adafruit](../../navigation/board_pattern/mcu_breakout/esp32/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit ESP32 Huzzah Breakout modules">](oomp_normalized/presentation/module_square.svg)

[Power supply](#power-supply-blocks) | [Programming](#programming-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Connector](#connector-blocks) | [Level translation](#level-translation-blocks)

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Diode or](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9f97d4&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [diode_or](../../navigation/functional_block/power_supply/diode_or/README.md) / [adafruit](../../navigation/functional_block/power_supply/diode_or/adafruit/README.md) / [adaf_9f97d4](../../navigation/functional_block/power_supply/diode_or/adafruit/adaf_9f97d4/README.md) | [D5 MBR120](https://oom.lt/electronic_diode_schottky_sod_123) (candidate) · [D6 MBR120](https://oom.lt/electronic_diode_schottky_sod_123) (candidate) |
| [B5 · AP2112-3.3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9f97d4&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112](../../navigation/functional_block/power_supply/linear_regulator/ap2112/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/ap2112/adafruit/README.md) / [adaf_9f97d4](../../navigation/functional_block/power_supply/linear_regulator/ap2112/adafruit/adaf_9f97d4/README.md) | [U1 AP2112-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C4 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9f97d4&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [adafruit](../../navigation/functional_block/programming/reset/adafruit/README.md) / [adaf_9f97d4](../../navigation/functional_block/programming/reset/adafruit/adaf_9f97d4/README.md) | SW1 KMR2 (unmatched) · [C5 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [R4 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [D1 1n4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |
| [B11 · Boot](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9f97d4&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [boot](../../navigation/functional_block/programming/boot/README.md) / [adafruit](../../navigation/functional_block/programming/boot/adafruit/README.md) / [adaf_9f97d4](../../navigation/functional_block/programming/boot/adafruit/adaf_9f97d4/README.md) | SW2 KMR2 (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9f97d4&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_9f97d4](../../navigation/functional_block/indicator/activity/adafruit/adaf_9f97d4/README.md) | [D3 RED](https://oom.lt/electronic_led_0805_red) · [R2 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · ESP32_WROOM32](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9f97d4&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [esp32](../../navigation/functional_block/controller/microcontroller/esp32/README.md) / [adafruit](../../navigation/functional_block/controller/microcontroller/esp32/adafruit/README.md) / [adaf_9f97d4](../../navigation/functional_block/controller/microcontroller/esp32/adafruit/adaf_9f97d4/README.md) | X1 ESP32_WROOM32 (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Battery](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9f97d4&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [adafruit](../../navigation/functional_block/connector/battery/adafruit/README.md) / [adaf_47254b](../../navigation/functional_block/connector/battery/adafruit/adaf_47254b/README.md) | X2 JSTPH (unmatched) |
| [B7 · Digital I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9f97d4&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_9f97d4](../../navigation/functional_block/connector/header/adafruit/adaf_9f97d4/README.md) | [JP2 HEADER-1X15](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_15_pin) |
| [B8 · UART serial](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9f97d4&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_9f97d4_b8](../../navigation/functional_block/connector/header/adafruit/adaf_9f97d4_b8/README.md) | [JP5 HEADER-1X15](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_15_pin) |
| [B9 · Uart](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9f97d4&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [adafruit](../../navigation/functional_block/connector/uart/adafruit/README.md) / [adaf_9f97d4](../../navigation/functional_block/connector/uart/adafruit/adaf_9f97d4/README.md) | [JP1 FTDI](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9f97d4&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [diode](../../navigation/functional_block/level_translation/diode/README.md) / [adafruit](../../navigation/functional_block/level_translation/diode/adafruit/README.md) / [adaf_9f97d4](../../navigation/functional_block/level_translation/diode/adafruit/adaf_9f97d4/README.md) | [D2 1n4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1 has UART and VIN. JP2 carries RESET_5V through D1 to EN. JP5 adds GPIO0 and RXD_5V. SW2 grounds GPIO0 independently of SW1 reset.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

11 blocks · 113 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B7) | Digital I/O | Connect external digital inputs or outputs · Exposes 3.3V, GND, GPI34, GPI35, GPIO12, GPIO13, GPIO14 and more · connects to X1 ESP32_WROOM32 / D1 1n4148 |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B8) | UART serial | Connect serial transmit and receive lines · Exposes GPIO0, GPIO2, GPIO4, GPIO5, GPIO15, GPIO16, GPIO17 and more · connects to X1 ESP32_WROOM32 / SW2 KMR2 |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B9) | UART serial | Connect serial transmit and receive lines · Exposes GND, RXD_5V, TXD, VIN · connects to D2 1n4148 / X1 ESP32_WROOM32 |
<!-- catalogue-blocks:end -->
