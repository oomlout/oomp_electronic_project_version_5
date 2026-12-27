# Hardware/gator-bit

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

OOMP matched **38 of 64 eligible references (59.4%)**. Those matches cover 13 distinct catalogue entries. The matcher excluded 92 other references. The PCB contains 128 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C5, C8, C11 | 7 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6, C14 | 2 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C9, C15, C16 | 3 | [`electronic_capacitor_0805_22_micro_farad`](https://oom.lt/electronic_capacitor_0805_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C10, C13 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D6, D14, D16 | 3 | [`electronic_diode_schottky_sod_323_infineon_bat60a`](https://oom.lt/electronic_diode_schottky_sod_323_infineon_bat60a) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D7, D9, D11 | 3 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H1, H2 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R4 | 2 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0603_390_ohm`](https://oom.lt/electronic_resistor_0603_390_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R7, R9, R11, R13, R15, R17, R19 | 8 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R12 | 1 | [`electronic_resistor_0603_240_ohm`](https://oom.lt/electronic_resistor_0603_240_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R21, R22, R23 | 3 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C12 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| D1 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| D2 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| D3 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| D4 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| D5 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| D8 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| D10 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| D12 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| D13 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| D15 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| D17 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| D18 | 120mA/40V/370mV | SOD-523 | Component family was inferred, but package size was not. |
| D19 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| J19 | POWER_JACKPTH_LOCK | POWER_JACK_PTH_LOCK | No supported OOMP component family could be inferred. |
| L1 | 1.5uH | XFL4020 | Component family was inferred, but package size was not. |
| LS1 | BUZZER-SMD | BUZZER-CCV | No supported OOMP component family could be inferred. |
| Q1 | 600mA/40V | SOT23-3 | Component family was inferred, but package size was not. |
| R2 | 10.2K | 0603 | The exact normalized component is not present in the OOMP parts directory. |
| R3 | 523k | 0603 | The exact normalized component is not present in the OOMP parts directory. |
| S1 | SWITCH-DPDT-SMD-AYZ0202 | SWITCH_DPDT_SMD_AYZ0202 | No supported OOMP component family could be inferred. |
| S3 | SWITCH-SPDT-SMD-AYZ0202 | SWITCH_DPDT_SMD_AYZ0202 | No supported OOMP component family could be inferred. |
| U1 | TPS63070 | TPS63070RNM | No supported OOMP component family could be inferred. |
| U2 | micro:bit | MICRO_BIT_RA_PTH | Component family was inferred, but package size was not. |
| U3 | TXB0104 | TSSOP14 | No supported OOMP component family could be inferred. |
| U4 | ADJ REG 1.5A | SOT223 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/gator_bit)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_gator_bit_gator_bit_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [adapter](../../navigation/board_pattern/adapter/README.md) / [sparkfun](../../navigation/board_pattern/adapter/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="gator bit modules">](oomp_normalized/presentation/module_square.svg)

[Power supply](#power-supply-blocks) | [Audio](#audio-blocks) | [Indicator](#indicator-blocks) | [Protection](#protection-blocks) | [Analog](#analog-blocks) | [Connector](#connector-blocks) | [Level translation](#level-translation-blocks)

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Adjustable rail](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [lm317](../../navigation/functional_block/power_supply/linear_regulator/lm317/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/lm317/sparkfun/README.md) / [spar_5d778d](../../navigation/functional_block/power_supply/linear_regulator/lm317/sparkfun/spar_5d778d/README.md) | U4 ADJ REG 1.5A (unmatched) · [R5 390](https://oom.lt/electronic_resistor_0603_390_ohm) · [R12 240](https://oom.lt/electronic_resistor_0603_240_ohm) · [C12 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt) (candidate) |
| [B2 · TPS63070 supply](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [buck_boost](../../navigation/functional_block/power_supply/switching_converter/buck_boost/README.md) / [tps63070](../../navigation/functional_block/power_supply/switching_converter/buck_boost/tps63070/README.md) / [sparkfun](../../navigation/functional_block/power_supply/switching_converter/buck_boost/tps63070/sparkfun/README.md) / [spar_5d778d](../../navigation/functional_block/power_supply/switching_converter/buck_boost/tps63070/sparkfun/spar_5d778d/README.md) | U1 TPS63070 (unmatched) · L1 1.5uH (unmatched) · [R1 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · [R2 10.2K](https://oom.lt/electronic_resistor_0603_10200_ohm) (candidate) · [R3 523k](https://oom.lt/electronic_resistor_0603_523000_ohm) (candidate) · [R4 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · [C8 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C9 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) · [C10 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C13 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C14 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) · [C15 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) · [C16 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) |
| [B32 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_f350ea](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_f350ea/README.md) | [C11 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B33 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_2ae693](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_2ae693/README.md) | [C6 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |
| [B34 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switch](../../navigation/functional_block/power_supply/switch/README.md) / [sparkfun](../../navigation/functional_block/power_supply/switch/sparkfun/README.md) / [spar_5d778d](../../navigation/functional_block/power_supply/switch/sparkfun/spar_5d778d/README.md) | S1 SWITCH-DPDT-SMD-AYZ0202 (unmatched) |

### Audio blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · P0 selection](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [buzzer](../../navigation/functional_block/audio/buzzer/README.md) / [sparkfun](../../navigation/functional_block/audio/buzzer/sparkfun/README.md) / [spar_5d778d](../../navigation/functional_block/audio/buzzer/sparkfun/spar_5d778d/README.md) | LS1 BUZZER-SMD (unmatched) · Q1 600mA/40V (unmatched) · [R8 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R6 100](https://oom.lt/electronic_resistor_0603_100_ohm) · S3 SWITCH-SPDT-SMD-AYZ0202 (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Five pixels](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [sparkfun](../../navigation/functional_block/indicator/addressable_led/sparkfun/README.md) / [spar_5d778d](../../navigation/functional_block/indicator/addressable_led/sparkfun/spar_5d778d/README.md) | D1 WS2812B (unmatched) · D2 WS2812B (unmatched) · D3 WS2812B (unmatched) · D4 WS2812B (unmatched) · D5 WS2812B (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B12 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_5d778d](../../navigation/functional_block/indicator/activity/sparkfun/spar_5d778d/README.md) | [D11 RED](https://oom.lt/electronic_led_0603_red) · [R23 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B13 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_5d778d](../../navigation/functional_block/indicator/status/power/sparkfun/spar_5d778d/README.md) | [D7 RED](https://oom.lt/electronic_led_0603_red) · [R21 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B14 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_5d778d_b14](../../navigation/functional_block/indicator/activity/sparkfun/spar_5d778d_b14/README.md) | [D9 RED](https://oom.lt/electronic_led_0603_red) · [R22 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Protection blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Clip 7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [input](../../navigation/functional_block/protection/input/README.md) / [sparkfun](../../navigation/functional_block/protection/input/sparkfun/README.md) / [spar_5d778d](../../navigation/functional_block/protection/input/sparkfun/spar_5d778d/README.md) | J7 GATOR (unmatched) · [R11 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [D12 3.6V](https://oom.lt/electronic_diode_zener_sod_323) (candidate) |
| [B6 · Clip 8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [input](../../navigation/functional_block/protection/input/README.md) / [sparkfun](../../navigation/functional_block/protection/input/sparkfun/README.md) / [spar_5d778d_b6](../../navigation/functional_block/protection/input/sparkfun/spar_5d778d_b6/README.md) | J8 GATOR (unmatched) · [R15 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [D15 3.6V](https://oom.lt/electronic_diode_zener_sod_323) (candidate) |
| [B7 · Clip 9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [input](../../navigation/functional_block/protection/input/README.md) / [sparkfun](../../navigation/functional_block/protection/input/sparkfun/README.md) / [spar_5d778d_b7](../../navigation/functional_block/protection/input/sparkfun/spar_5d778d_b7/README.md) | J9 GATOR (unmatched) · [R17 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [D17 3.6V](https://oom.lt/electronic_diode_zener_sod_323) (candidate) |
| [B8 · Clip 10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [input](../../navigation/functional_block/protection/input/README.md) / [sparkfun](../../navigation/functional_block/protection/input/sparkfun/README.md) / [spar_5d778d_b8](../../navigation/functional_block/protection/input/sparkfun/spar_5d778d_b8/README.md) | J10 GATOR (unmatched) · [R19 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [D19 3.6V](https://oom.lt/electronic_diode_zener_sod_323) (candidate) |
| [B9 · Clip 11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [input](../../navigation/functional_block/protection/input/README.md) / [sparkfun](../../navigation/functional_block/protection/input/sparkfun/README.md) / [spar_5d778d_b9](../../navigation/functional_block/protection/input/sparkfun/spar_5d778d_b9/README.md) | J11 GATOR (unmatched) · [R7 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [D8 3.6V](https://oom.lt/electronic_diode_zener_sod_323) (candidate) |
| [B10 · Clip 15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [input](../../navigation/functional_block/protection/input/README.md) / [sparkfun](../../navigation/functional_block/protection/input/sparkfun/README.md) / [spar_5d778d_b10](../../navigation/functional_block/protection/input/sparkfun/spar_5d778d_b10/README.md) | J15 GATOR (unmatched) · [R13 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [D13 3.6V](https://oom.lt/electronic_diode_zener_sod_323) (candidate) |
| [B11 · Clip 18](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [input](../../navigation/functional_block/protection/input/README.md) / [sparkfun](../../navigation/functional_block/protection/input/sparkfun/README.md) / [spar_5d778d_b11](../../navigation/functional_block/protection/input/sparkfun/spar_5d778d_b11/README.md) | J18 GATOR (unmatched) · [R9 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [D10 3.6V](https://oom.lt/electronic_diode_zener_sod_323) (candidate) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [sparkfun](../../navigation/functional_block/analog/diode/sparkfun/README.md) / [spar_5d778d](../../navigation/functional_block/analog/diode/sparkfun/spar_5d778d/README.md) | [D18 120mA/40V/370mV](https://oom.lt/electronic_diode_schottky_sod_523) (candidate) |
| [B16 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [sparkfun](../../navigation/functional_block/analog/diode/sparkfun/README.md) / [spar_1452b7_b10](../../navigation/functional_block/analog/diode/sparkfun/spar_1452b7_b10/README.md) | [D14 3A/10V/280mV](https://oom.lt/electronic_diode_schottky_sod_323_infineon_bat60a) |
| [B17 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [sparkfun](../../navigation/functional_block/analog/diode/sparkfun/README.md) / [spar_5d778d_b17](../../navigation/functional_block/analog/diode/sparkfun/spar_5d778d_b17/README.md) | [D16 3A/10V/280mV](https://oom.lt/electronic_diode_schottky_sod_323_infineon_bat60a) |
| [B18 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [sparkfun](../../navigation/functional_block/analog/diode/sparkfun/README.md) / [spar_5d778d_b18](../../navigation/functional_block/analog/diode/sparkfun/spar_5d778d_b18/README.md) | [D6 3A/10V/280mV](https://oom.lt/electronic_diode_schottky_sod_323_infineon_bat60a) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Barrel](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [barrel](../../navigation/functional_block/connector/barrel/README.md) / [sparkfun](../../navigation/functional_block/connector/barrel/sparkfun/README.md) / [spar_5d778d](../../navigation/functional_block/connector/barrel/sparkfun/spar_5d778d/README.md) | J19 POWER_JACKPTH_LOCK (unmatched) |
| [B20 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_5d778d](../../navigation/functional_block/connector/contact/sparkfun/spar_5d778d/README.md) | J1 GATOR (unmatched) |
| [B21 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_5d778d_b21](../../navigation/functional_block/connector/contact/sparkfun/spar_5d778d_b21/README.md) | J12 GATOR (unmatched) |
| [B22 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_5d778d_b22](../../navigation/functional_block/connector/contact/sparkfun/spar_5d778d_b22/README.md) | J13 GATOR (unmatched) |
| [B23 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_5d778d_b23](../../navigation/functional_block/connector/contact/sparkfun/spar_5d778d_b23/README.md) | J14 GATOR (unmatched) |
| [B24 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_5d778d_b24](../../navigation/functional_block/connector/contact/sparkfun/spar_5d778d_b24/README.md) | J16 GATOR (unmatched) |
| [B25 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_5d778d_b25](../../navigation/functional_block/connector/contact/sparkfun/spar_5d778d_b25/README.md) | J17 GATOR (unmatched) |
| [B26 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_5d778d_b26](../../navigation/functional_block/connector/contact/sparkfun/spar_5d778d_b26/README.md) | J2 GATOR (unmatched) |
| [B27 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_5d778d_b27](../../navigation/functional_block/connector/contact/sparkfun/spar_5d778d_b27/README.md) | J3 GATOR (unmatched) |
| [B28 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_5d778d_b26](../../navigation/functional_block/connector/contact/sparkfun/spar_5d778d_b26/README.md) | J4 GATOR (unmatched) |
| [B29 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_5d778d_b29](../../navigation/functional_block/connector/contact/sparkfun/spar_5d778d_b29/README.md) | J6 GATOR (unmatched) |
| [B30 · Microbit](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [host](../../navigation/functional_block/connector/host/README.md) / [microbit](../../navigation/functional_block/connector/host/microbit/README.md) / [sparkfun](../../navigation/functional_block/connector/host/microbit/sparkfun/README.md) / [spar_5d778d](../../navigation/functional_block/connector/host/microbit/sparkfun/spar_5d778d/README.md) | U2 micro:bit (unmatched) |

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B31 · Txb0104](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [txb0104](../../navigation/functional_block/level_translation/integrated/txb0104/README.md) / [sparkfun](../../navigation/functional_block/level_translation/integrated/txb0104/sparkfun/README.md) / [spar_5d778d](../../navigation/functional_block/level_translation/integrated/txb0104/sparkfun/spar_5d778d/README.md) | U3 TXB0104 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U2 is a micro:bit card-edge socket. Clip pairs retain repeated contacts. P0 switches between the buzzer and PD path. P12LL drives the LED chain through U3. S1 switches the two output rails.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

34 blocks · 236 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[D1](oomp_normalized/presentation/functional_blocks.html#B4) → [D2](oomp_normalized/presentation/functional_blocks.html#B4) → [D3](oomp_normalized/presentation/functional_blocks.html#B4) → [D4](oomp_normalized/presentation/functional_blocks.html#B4) → [D5](oomp_normalized/presentation/functional_blocks.html#B4)

Input side · U3.13

Output side · no further contact on this net
<!-- catalogue-blocks:end -->
