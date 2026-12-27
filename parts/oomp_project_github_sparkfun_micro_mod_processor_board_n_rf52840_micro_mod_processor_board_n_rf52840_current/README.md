# Hardware/MicroMod_Processor_Board-nRF52840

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

OOMP matched **13 of 17 eligible references (76.5%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 32 other references. The PCB contains 31 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C6 | 2 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3 | 2 | [`electronic_capacitor_0402_15_pico_farad`](https://oom.lt/electronic_capacitor_0402_15_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C5 | 2 | [`electronic_capacitor_0402_10_micro_farad`](https://oom.lt/electronic_capacitor_0402_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3 | 2 | [`electronic_resistor_0402_27_ohm`](https://oom.lt/electronic_resistor_0402_27_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5 | 2 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Y1 | 1 | [`electronic_crystal_3215_surface_mount_2_pin_32_768_khz_12_5_pf`](https://oom.lt/electronic_crystal_3215_surface_mount_2_pin_32_768_khz_12_5_pf) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D2 | 1A/23V/620mV | SOD-323 | Component family was inferred, but package size was not. |
| J1 | MICROMOD-2222 | M.2-CARD-E-22 | No supported OOMP component family could be inferred. |
| U1 | W25QXX128MBIT-6X5 | WSON-8-6X5 | No supported OOMP component family could be inferred. |
| U2 | MDBT50Q | MDBT50Q | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/MicroMod_Processor_Board-nRF52840)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a2973c) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_micro_mod_processor_board_n_rf52840_micro_mod_processor_board_n_rf52840_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [micromod](../../navigation/board_pattern/mcu_breakout/micromod/README.md) / [sparkfun](../../navigation/board_pattern/mcu_breakout/micromod/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Micro Mod Processor Board n RF52840 modules">](oomp_normalized/presentation/module_square.svg)

[Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Analog](#analog-blocks) | [Clock](#clock-blocks) | [Connector](#connector-blocks) | [Memory](#memory-blocks) | [Power supply](#power-supply-blocks) | [Programming](#programming-blocks)

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a2973c&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_484015](../../navigation/functional_block/indicator/activity/sparkfun/spar_484015/README.md) | [D1 BLUE](https://oom.lt/electronic_led_0603_blue) · [R1 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · MDBT50Q](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a2973c&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [module](../../navigation/functional_block/controller/module/README.md) / [mdbt50q](../../navigation/functional_block/controller/module/mdbt50q/README.md) / [sparkfun](../../navigation/functional_block/controller/module/mdbt50q/sparkfun/README.md) / [spar_a2973c](../../navigation/functional_block/controller/module/mdbt50q/sparkfun/spar_a2973c/README.md) | U2 MDBT50Q (unmatched) · [C4 10uF](https://oom.lt/electronic_capacitor_0402_10_micro_farad) · [C5 10uF](https://oom.lt/electronic_capacitor_0402_10_micro_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a2973c&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_a2973c](../../navigation/functional_block/analog/capacitor/sparkfun/spar_a2973c/README.md) | [C2 15pF](https://oom.lt/electronic_capacitor_0402_15_pico_farad) |
| [B4 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a2973c&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_a2973c_b4](../../navigation/functional_block/analog/capacitor/sparkfun/spar_a2973c_b4/README.md) | [C3 15pF](https://oom.lt/electronic_capacitor_0402_15_pico_farad) |
| [B5 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a2973c&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [sparkfun](../../navigation/functional_block/analog/diode/sparkfun/README.md) / [spar_a2973c](../../navigation/functional_block/analog/diode/sparkfun/spar_a2973c/README.md) | [D2 1A/23V/620mV](https://oom.lt/electronic_diode_schottky_sod_323) (candidate) |
| [B6 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a2973c&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_a2973c](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_a2973c/README.md) | [R4 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B7 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a2973c&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_a2973c](../../navigation/functional_block/analog/resistor/sparkfun/spar_a2973c/README.md) | [R2 27OHM](https://oom.lt/electronic_resistor_0402_27_ohm) |
| [B8 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a2973c&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_a2973c_b8](../../navigation/functional_block/analog/resistor/sparkfun/spar_a2973c_b8/README.md) | [R3 27OHM](https://oom.lt/electronic_resistor_0402_27_ohm) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Crystal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a2973c&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [sparkfun](../../navigation/functional_block/clock/crystal/sparkfun/README.md) / [spar_a2973c](../../navigation/functional_block/clock/crystal/sparkfun/spar_a2973c/README.md) | [Y1 32.768kHz](https://oom.lt/electronic_crystal_3215_surface_mount_2_pin_32_768_khz_12_5_pf) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Card edge](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a2973c&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [card_edge](../../navigation/functional_block/connector/card_edge/README.md) / [sparkfun](../../navigation/functional_block/connector/card_edge/sparkfun/README.md) / [spar_a2973c](../../navigation/functional_block/connector/card_edge/sparkfun/spar_a2973c/README.md) | J1 MICROMOD-2222 (unmatched) |

### Memory blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Flash](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a2973c&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [flash](../../navigation/functional_block/memory/flash/README.md) / [sparkfun](../../navigation/functional_block/memory/flash/sparkfun/README.md) / [spar_a2973c](../../navigation/functional_block/memory/flash/sparkfun/spar_a2973c/README.md) | U1 W25QXX128MBIT-6X5 (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a2973c&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_91f4a3](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_91f4a3/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B13 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a2973c&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_91f4a3](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_91f4a3/README.md) | [C6 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a2973c&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [sparkfun](../../navigation/functional_block/programming/reset_bias/sparkfun/README.md) / [spar_d1a3bf](../../navigation/functional_block/programming/reset_bias/sparkfun/spar_d1a3bf/README.md) | [R5 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Flash shares SDIO lines. Check FLASH_CS before enabling another bus device. J1 is the MicroMod card edge.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

14 blocks · 167 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
