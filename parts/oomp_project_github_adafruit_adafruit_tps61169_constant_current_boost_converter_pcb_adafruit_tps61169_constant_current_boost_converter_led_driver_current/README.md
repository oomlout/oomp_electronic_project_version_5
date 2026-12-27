# Adafruit TPS61169 Constant Current Boost Converter LED Driver

[OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## Component matching

OOMP matched **13 of 21 eligible references (61.9%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 38 other references. The PCB contains 42 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C8 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C7 | 1 | [`electronic_capacitor_0805_22_micro_farad`](https://oom.lt/electronic_capacitor_0805_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R7 | 2 | [`electronic_resistor_0603_8_2_ohm`](https://oom.lt/electronic_resistor_0603_8_2_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0603_1_ohm`](https://oom.lt/electronic_resistor_0603_1_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$7, U$18, U$19, U$20 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D2 | PMEG4010ER | SOD-123FL | Component family was inferred, but package size was not. |
| L1 | 6.8~10uH/2A | INDUCTOR_5X5MM_NR5040_NOTHERMALS | No supported OOMP component family could be inferred. |
| R2 | 4.2 ohm | 0603-NO | The exact normalized component is not present in the OOMP parts directory. |
| R5 | 2.1 ohm | 0603-NO | The exact normalized component is not present in the OOMP parts directory. |
| SW2 | 4DIP 1.27mm | DIPSWITCH_4PIN_1.27 | No supported OOMP component family could be inferred. |
| U3 | TPS61169 | SC70-5 | No supported OOMP component family could be inferred. |
| X1 | 3.5MM 2P | TERMBLOCK_1X2-3.5MM | No supported OOMP component family could be inferred. |
| X2 | 3.5MM 2P | TERMBLOCK_1X2-3.5MM | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-TPS61169-Constant-Current-Boost-Converter-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=72edaa) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_tps61169_constant_current_boost_converter_pcb_adafruit_tps61169_constant_current_boost_converter_led_driver_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [lighting](../../navigation/board_pattern/lighting/README.md) / [adafruit](../../navigation/board_pattern/lighting/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit TPS61169 Constant Current Boost Converter LED Driver modules">](oomp_normalized/presentation/module_square.svg)

[Power supply](#power-supply-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks)

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · LED boost](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=72edaa&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [tps61169](../../navigation/functional_block/power_supply/switching_converter/tps61169/README.md) / [adafruit](../../navigation/functional_block/power_supply/switching_converter/tps61169/adafruit/README.md) / [adaf_72edaa](../../navigation/functional_block/power_supply/switching_converter/tps61169/adafruit/adaf_72edaa/README.md) | U3 TPS61169 (unmatched) · L1 6.8~10uH/2A (unmatched) · [D2 PMEG4010ER](https://oom.lt/electronic_diode_schottky_sod_123) (candidate) · [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [C2 1uF/50V](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C8 1uF/50V](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C7 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Sense selection](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=72edaa&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [current_select](../../navigation/functional_block/configuration/current_select/README.md) / [adafruit](../../navigation/functional_block/configuration/current_select/adafruit/README.md) / [adaf_72edaa](../../navigation/functional_block/configuration/current_select/adafruit/adaf_72edaa/README.md) | SW2 4DIP 1.27mm (unmatched) · [R4 1 ohm](https://oom.lt/electronic_resistor_0603_1_ohm) · [R5 2.1 ohm](https://oom.lt/electronic_resistor_0603_2_1_ohm) (candidate) · [R2 4.2 ohm](https://oom.lt/electronic_resistor_0603_4_2_ohm) (candidate) · [R3 8.2 ohm](https://oom.lt/electronic_resistor_0603_8_2_ohm) · [R7 8.2 ohm](https://oom.lt/electronic_resistor_0603_8_2_ohm) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · LED boost and PWM](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=72edaa&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_72edaa](../../navigation/functional_block/connector/header/adafruit/adaf_72edaa/README.md) | [JP1 HEADER-1X576MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |
| [B4 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=72edaa&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [adafruit](../../navigation/functional_block/connector/terminal/adafruit/README.md) / [adaf_72edaa](../../navigation/functional_block/connector/terminal/adafruit/adaf_72edaa/README.md) | X1 3.5MM 2P (unmatched) |
| [B5 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=72edaa&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [adafruit](../../navigation/functional_block/connector/terminal/adafruit/README.md) / [adaf_72edaa_b5](../../navigation/functional_block/connector/terminal/adafruit/adaf_72edaa_b5/README.md) | X2 3.5MM 2P (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

VIN supplies L1. D2 cathode is on the +24V net, a label only. LEDK returns to FB through a selectable sense bank. SW2 settings unknown.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

5 blocks · 46 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B3) | LED boost and PWM | VIN supplies U3. PWM reaches SHDN. Pins 4 and 5 share +24V and LEDK with X1. LEDK also reaches FB. |
<!-- catalogue-blocks:end -->
