# Adafruit 3.5in 480x320 FeatherWing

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

OOMP matched **18 of 31 eligible references (58.1%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 65 other references. The PCB contains 66 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C16, C20 | 3 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3, C4, C5 | 4 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C18 | 1 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0805_12_ohm`](https://oom.lt/electronic_resistor_0805_12_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R5, R8 | 3 | [`electronic_resistor_0805_100000_ohm`](https://oom.lt/electronic_resistor_0805_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R12 | 2 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$7, U$15, U$16, U$17 | 4 | [`mechanical_mounting_hole_3_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_3_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | MM3Z24VT1G | SMADIODE | Component family was inferred, but package size was not. |
| D2 | MBR0540 | SOD-123 | Component family was inferred, but package size was not. |
| D3 | MBR120 | SOD-123 | Component family was inferred, but package size was not. |
| D4 | MBR120 | SOD-123 | Component family was inferred, but package size was not. |
| ENABLE0 | Slide Switch | EG1390 | No supported OOMP component family could be inferred. |
| IC4 | APX803-SAG | SOT23 | No supported OOMP component family could be inferred. |
| L1 | 15uH | INDUCTOR_5X5MM_NR5040_NOTHERMALS | Component family was inferred, but package size was not. |
| MS2 | FEATHERWING_SMTDUAL | FEATHERWING_SMT2 | No supported OOMP component family could be inferred. |
| SW1 | EVQQ2 | EVQ-Q2_SMALLER | No supported OOMP component family could be inferred. |
| U2 | STMPE811 | QFN16_3MM | No supported OOMP component family could be inferred. |
| U3 | FAN5333BSX | SOT23-5@1 | No supported OOMP component family could be inferred. |
| X1 | MicroSD | MICROSD | No supported OOMP component family could be inferred. |
| X2 | 3.5" TFT | TFT_3.5IN_320X480_50PIN | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-3.5in-TFT-Featherwing-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_3_5in_tft_featherwing_pcb_adafruit_3_5in_480x320_feather_wing_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display_shield](../../navigation/board_pattern/display_shield/README.md) / [spi](../../navigation/board_pattern/display_shield/spi/README.md) / [adafruit](../../navigation/board_pattern/display_shield/spi/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit 3.5in 480x320 Feather Wing modules">](oomp_normalized/presentation/module_square.svg)

[Programming](#programming-blocks) | [Power supply](#power-supply-blocks) | [Drive](#drive-blocks) | [Display](#display-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks) | [Memory](#memory-blocks) | [Test](#test-blocks)

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reset monitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [adafruit](../../navigation/functional_block/programming/reset/adafruit/README.md) / [adaf_a67888](../../navigation/functional_block/programming/reset/adafruit/adaf_a67888/README.md) | IC4 APX803-SAG (unmatched) · [R6 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Supply steering](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [diode_or](../../navigation/functional_block/power_supply/diode_or/README.md) / [adafruit](../../navigation/functional_block/power_supply/diode_or/adafruit/README.md) / [adaf_a67888](../../navigation/functional_block/power_supply/diode_or/adafruit/adaf_a67888/README.md) | [D3 MBR120](https://oom.lt/electronic_diode_schottky_sod_123) (candidate) · [D4 MBR120](https://oom.lt/electronic_diode_schottky_sod_123) (candidate) |
| [B18 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_f1f7d9_b18_revision_2](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_f1f7d9_b18_revision_2/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B19 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_b7ddcd](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_b7ddcd/README.md) | [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B20 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_b7ddcd](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_b7ddcd/README.md) | [C4 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B21 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_f1f7d9_b18_revision_2](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_f1f7d9_b18_revision_2/README.md) | [C5 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B22 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_27a5af](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_27a5af/README.md) | [C1 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |
| [B23 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_a67888](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_a67888/README.md) | [C16 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |

### Drive blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Backlight boost](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [backlight](../../navigation/functional_block/drive/backlight/README.md) / [adafruit](../../navigation/functional_block/drive/backlight/adafruit/README.md) / [adaf_a67888](../../navigation/functional_block/drive/backlight/adafruit/adaf_a67888/README.md) | U3 FAN5333BSX (unmatched) · L1 15uH (unmatched) · [D2 MBR0540](https://oom.lt/electronic_diode_schottky_sod_123) (candidate) · [R1 12Ω](https://oom.lt/electronic_resistor_0805_12_ohm) · [C18 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) · [C20 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · D1 MM3Z24VT1G (unmatched) |

### Display blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · 3.5" TFT](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [adafruit](../../navigation/functional_block/display/panel/adafruit/README.md) / [adaf_a67888](../../navigation/functional_block/display/panel/adafruit/adaf_a67888/README.md) | X2 3.5" TFT (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_a67888](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_a67888/README.md) | [R2 100K](https://oom.lt/electronic_resistor_0805_100000_ohm) |
| [B6 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_a67888_b6](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_a67888_b6/README.md) | [R5 100K](https://oom.lt/electronic_resistor_0805_100000_ohm) |
| [B7 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_a67888_b7](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_a67888_b7/README.md) | [R8 100K](https://oom.lt/electronic_resistor_0805_100000_ohm) |
| [B8 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_a67888_b8](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_a67888_b8/README.md) | [R12 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_e177d4](../../navigation/functional_block/configuration/strap/adafruit/adaf_e177d4/README.md) | SJ1 SOLDERJUMPER_CLOSED (unmatched) |
| [B10 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_a67888](../../navigation/functional_block/configuration/strap/adafruit/adaf_a67888/README.md) | SJ2 SOLDERJUMPER_CLOSED (unmatched) |
| [B11 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_322084_b9](../../navigation/functional_block/configuration/strap/adafruit/adaf_322084_b9/README.md) | SJ3 SOLDERJUMPER_CLOSED (unmatched) |
| [B12 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_e177d4_b19](../../navigation/functional_block/configuration/strap/adafruit/adaf_e177d4_b19/README.md) | SJ4 SOLDERJUMPER_CLOSED (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Feather](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [feather](../../navigation/functional_block/connector/feather/README.md) / [adafruit](../../navigation/functional_block/connector/feather/adafruit/README.md) / [adaf_a67888](../../navigation/functional_block/connector/feather/adafruit/adaf_a67888/README.md) | MS2 FEATHERWING_SMTDUAL (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_a67888](../../navigation/functional_block/input/switch/adafruit/adaf_a67888/README.md) | SW1 EVQQ2 (unmatched) |
| [B15 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_a67888_b15](../../navigation/functional_block/input/switch/adafruit/adaf_a67888_b15/README.md) | ENABLE0 Slide Switch (unmatched) |
| [B16 · Touch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [touch](../../navigation/functional_block/input/touch/README.md) / [adafruit](../../navigation/functional_block/input/touch/adafruit/README.md) / [adaf_a67888](../../navigation/functional_block/input/touch/adafruit/adaf_a67888/README.md) | U2 STMPE811 (unmatched) |

### Memory blocks

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Removable](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [adafruit](../../navigation/functional_block/memory/removable/adafruit/README.md) / [adaf_a67888](../../navigation/functional_block/memory/removable/adafruit/adaf_a67888/README.md) | X1 MicroSD (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_e177d4_b39](../../navigation/functional_block/test/contact/adafruit/adaf_e177d4_b39/README.md) | TP1 TESTPOINTPAD2MM (unmatched) |
| [B25 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_e177d4](../../navigation/functional_block/test/contact/adafruit/adaf_e177d4/README.md) | TP10 TESTPOINTPAD2MM (unmatched) |
| [B26 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_e177d4_b30](../../navigation/functional_block/test/contact/adafruit/adaf_e177d4_b30/README.md) | TP11 TESTPOINTPAD2MM (unmatched) |
| [B27 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_e177d4_b31](../../navigation/functional_block/test/contact/adafruit/adaf_e177d4_b31/README.md) | TP12 TESTPOINTPAD2MM (unmatched) |
| [B28 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_e177d4_b32](../../navigation/functional_block/test/contact/adafruit/adaf_e177d4_b32/README.md) | TP13 TESTPOINTPAD2MM (unmatched) |
| [B29 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_e177d4_b33](../../navigation/functional_block/test/contact/adafruit/adaf_e177d4_b33/README.md) | TP14 TESTPOINTPAD2MM (unmatched) |
| [B30 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_e177d4_b34](../../navigation/functional_block/test/contact/adafruit/adaf_e177d4_b34/README.md) | TP15 TESTPOINTPAD2MM (unmatched) |
| [B31 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_e177d4_b35](../../navigation/functional_block/test/contact/adafruit/adaf_e177d4_b35/README.md) | TP16 TESTPOINTPAD2MM (unmatched) |
| [B32 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_e177d4_b36](../../navigation/functional_block/test/contact/adafruit/adaf_e177d4_b36/README.md) | TP17 TESTPOINTPAD2MM (unmatched) |
| [B33 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_e177d4_b37](../../navigation/functional_block/test/contact/adafruit/adaf_e177d4_b37/README.md) | TP18 TESTPOINTPAD2MM (unmatched) |
| [B34 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_e177d4_b38](../../navigation/functional_block/test/contact/adafruit/adaf_e177d4_b38/README.md) | TP19 TESTPOINTPAD2MM (unmatched) |
| [B35 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_a67888](../../navigation/functional_block/test/contact/adafruit/adaf_a67888/README.md) | TP2 TESTPOINTPAD2MM (unmatched) |
| [B36 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_e177d4_b40](../../navigation/functional_block/test/contact/adafruit/adaf_e177d4_b40/README.md) | TP20 TESTPOINTPAD2MM (unmatched) |
| [B37 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_e177d4_b41](../../navigation/functional_block/test/contact/adafruit/adaf_e177d4_b41/README.md) | TP21 TESTPOINTPAD2MM (unmatched) |
| [B38 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_e177d4_b42](../../navigation/functional_block/test/contact/adafruit/adaf_e177d4_b42/README.md) | TP22 TESTPOINTPAD2MM (unmatched) |
| [B39 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_e177d4_b43](../../navigation/functional_block/test/contact/adafruit/adaf_e177d4_b43/README.md) | TP23 TESTPOINTPAD2MM (unmatched) |
| [B40 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_e177d4_b44](../../navigation/functional_block/test/contact/adafruit/adaf_e177d4_b44/README.md) | TP24 TESTPOINTPAD2MM (unmatched) |
| [B41 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B41)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_e177d4_b45](../../navigation/functional_block/test/contact/adafruit/adaf_e177d4_b45/README.md) | TP25 TESTPOINTPAD2MM (unmatched) |
| [B42 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B42)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_e177d4_b46](../../navigation/functional_block/test/contact/adafruit/adaf_e177d4_b46/README.md) | TP26 TESTPOINTPAD2MM (unmatched) |
| [B43 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B43)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_e177d4_b47](../../navigation/functional_block/test/contact/adafruit/adaf_e177d4_b47/README.md) | TP27 TESTPOINTPAD2MM (unmatched) |
| [B44 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B44)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_a67888_b44](../../navigation/functional_block/test/contact/adafruit/adaf_a67888_b44/README.md) | TP4 TESTPOINTPAD2MM (unmatched) |
| [B45 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B45)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_e177d4_b50](../../navigation/functional_block/test/contact/adafruit/adaf_e177d4_b50/README.md) | TP5 TESTPOINTPAD2MM (unmatched) |
| [B46 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B46)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_e177d4_b51](../../navigation/functional_block/test/contact/adafruit/adaf_e177d4_b51/README.md) | TP6 TESTPOINTPAD2MM (unmatched) |
| [B47 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B47)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_e177d4_b52](../../navigation/functional_block/test/contact/adafruit/adaf_e177d4_b52/README.md) | TP7 TESTPOINTPAD2MM (unmatched) |
| [B48 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B48)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_e177d4_b53](../../navigation/functional_block/test/contact/adafruit/adaf_e177d4_b53/README.md) | TP8 TESTPOINTPAD2MM (unmatched) |
| [B49 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B49)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_e177d4_b54](../../navigation/functional_block/test/contact/adafruit/adaf_e177d4_b54/README.md) | TP9 TESTPOINTPAD2MM (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Check FAN5333BSX vs FAN5331 and STMPE811 vs STMPE610. RT_CS selects the SPI touch path.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

49 blocks · 223 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [MS2](oomp_normalized/presentation/functional_blocks.html#B13) | Feather display and touch | SCLK, MOSI and MISO serve the display, card and touch controller with separate selects. |
<!-- catalogue-blocks:end -->
