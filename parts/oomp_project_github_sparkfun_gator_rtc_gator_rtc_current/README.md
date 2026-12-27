# Hardware/Gator_rtc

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

OOMP matched **9 of 15 eligible references (60.0%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 51 other references. The PCB contains 53 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| BT1 | 1 | [`electronic_battery_coin_cell_6_8_mm_maxell_ml414h`](https://oom.lt/electronic_battery_coin_cell_6_8_mm_maxell_ml414h) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C4 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5, R8, R9, R10 | 5 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7 | 1 | [`electronic_resistor_0603_470_ohm`](https://oom.lt/electronic_resistor_0603_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D2 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| D4 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| D5 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| Q2 | 2.5A/30V/105mΩ | SOT23-3 | Component family was inferred, but package size was not. |
| S2 | MOMENTARY-SWITCH-SPST-2-SMD-5.2MM-TALL | TACTILE_SWITCH_SMD_5.2MM | No supported OOMP component family could be inferred. |
| U3 | RV-3028 | RV-3028 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/gator_rtc)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb1a4c) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_gator_rtc_gator_rtc_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [realtime_clock](../../navigation/board_pattern/realtime_clock/README.md) / [i2c](../../navigation/board_pattern/realtime_clock/i2c/README.md) / [sparkfun](../../navigation/board_pattern/realtime_clock/i2c/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Gator rtc modules">](oomp_normalized/presentation/module_square.svg)

[Power supply](#power-supply-blocks) | [Battery](#battery-blocks) | [Communication](#communication-blocks) | [Clock](#clock-blocks) | [Analog](#analog-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks) | [Protection](#protection-blocks)

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Supply switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb1a4c&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [mosfet](../../navigation/functional_block/power_supply/mosfet/README.md) / [sparkfun](../../navigation/functional_block/power_supply/mosfet/sparkfun/README.md) / [spar_eb1a4c](../../navigation/functional_block/power_supply/mosfet/sparkfun/spar_eb1a4c/README.md) | Q2 2.5A/30V/105mΩ (unmatched) · [D2 3.6V](https://oom.lt/electronic_diode_zener_sod_323) (candidate) · [R8 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Battery blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · RTC backup](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb1a4c&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [backup](../../navigation/functional_block/battery/backup/README.md) / [sparkfun](../../navigation/functional_block/battery/backup/sparkfun/README.md) / [spar_eb1a4c](../../navigation/functional_block/battery/backup/sparkfun/spar_eb1a4c/README.md) | [BT1 ML414H_IV01E_BATTERY](https://oom.lt/electronic_battery_coin_cell_6_8_mm_maxell_ml414h) · [R7 470](https://oom.lt/electronic_resistor_0603_470_ohm) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb1a4c&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [sparkfun](../../navigation/functional_block/communication/i2c/pullups/sparkfun/README.md) / [spar_eb1a4c](../../navigation/functional_block/communication/i2c/pullups/sparkfun/spar_eb1a4c/README.md) | [R4 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R5 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · RV-3028](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb1a4c&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [realtime](../../navigation/functional_block/clock/realtime/README.md) / [rv3028](../../navigation/functional_block/clock/realtime/rv3028/README.md) / [sparkfun](../../navigation/functional_block/clock/realtime/rv3028/sparkfun/README.md) / [spar_eb1a4c](../../navigation/functional_block/clock/realtime/rv3028/sparkfun/spar_eb1a4c/README.md) | U3 RV-3028 (unmatched) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb1a4c&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_eb1a4c](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_eb1a4c/README.md) | [R9 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B6 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb1a4c&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_eb1a4c](../../navigation/functional_block/analog/resistor/sparkfun/spar_eb1a4c/README.md) | [R10 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb1a4c&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_c5865a_b14](../../navigation/functional_block/connector/contact/sparkfun/spar_c5865a_b14/README.md) | J10 GATORGATOR_MINI (unmatched) |
| [B8 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb1a4c&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_c5865a](../../navigation/functional_block/connector/contact/sparkfun/spar_c5865a/README.md) | J2 GATORGATOR_MINI (unmatched) |
| [B9 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb1a4c&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_c5865a_b12](../../navigation/functional_block/connector/contact/sparkfun/spar_c5865a_b12/README.md) | J3 GATORGATOR_MINI (unmatched) |
| [B10 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb1a4c&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_eb1a4c](../../navigation/functional_block/connector/contact/sparkfun/spar_eb1a4c/README.md) | J4 GATORGATOR_MINI (unmatched) |
| [B11 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb1a4c&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_c5865a_b14](../../navigation/functional_block/connector/contact/sparkfun/spar_c5865a_b14/README.md) | J6 GATORGATOR_MINI (unmatched) |
| [B12 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb1a4c&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_c5865a](../../navigation/functional_block/connector/contact/sparkfun/spar_c5865a/README.md) | J7 GATORGATOR_MINI (unmatched) |
| [B13 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb1a4c&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_c5865a_b12](../../navigation/functional_block/connector/contact/sparkfun/spar_c5865a_b12/README.md) | J8 GATORGATOR_MINI (unmatched) |
| [B14 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb1a4c&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_eb1a4c](../../navigation/functional_block/connector/contact/sparkfun/spar_eb1a4c/README.md) | J9 GATORGATOR_MINI (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb1a4c&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_eb1a4c](../../navigation/functional_block/input/switch/sparkfun/spar_eb1a4c/README.md) | S2 MOMENTARY-SWITCH-SPST-2-SMD-5.2MM-TALL (unmatched) |

### Protection blocks

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Clamp](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb1a4c&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [clamp](../../navigation/functional_block/protection/clamp/README.md) / [sparkfun](../../navigation/functional_block/protection/clamp/sparkfun/README.md) / [spar_eb1a4c](../../navigation/functional_block/protection/clamp/sparkfun/spar_eb1a4c/README.md) | [D4 3.6V](https://oom.lt/electronic_diode_zener_sod_323) (candidate) |
| [B17 · Clamp](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb1a4c&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [clamp](../../navigation/functional_block/protection/clamp/README.md) / [sparkfun](../../navigation/functional_block/protection/clamp/sparkfun/README.md) / [spar_eb1a4c_b17](../../navigation/functional_block/protection/clamp/sparkfun/spar_eb1a4c_b17/README.md) | [D5 3.6V](https://oom.lt/electronic_diode_zener_sod_323) (candidate) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

S2 pulls EVI low. R7 couples BT1 to VBACKUP. D4 and D5 shunt SDA and SCL to ground.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

17 blocks · 47 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
