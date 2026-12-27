# Hardware/GatorLog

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

OOMP matched **8 of 16 eligible references (50.0%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 44 other references. The PCB contains 46 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2, C3 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D2 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| D4 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| D5 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| D6 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| Q1 | 16MHZ | RESONATOR-SMD | Component family was inferred, but package size was not. |
| Q3 | 2.5A/30V/105mΩ | SOT23-3 | Component family was inferred, but package size was not. |
| U1 | ATMEGA328P_TQFP | TQFP32-08 | No supported OOMP component family could be inferred. |
| U3 | microSD Socket | MICROSD_1_1 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/gator_log)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5f6f15) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_gator_log_gator_log_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [data_logger](../../navigation/board_pattern/data_logger/README.md) / [serial](../../navigation/board_pattern/data_logger/serial/README.md) / [sparkfun](../../navigation/board_pattern/data_logger/serial/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Gator Log modules">](oomp_normalized/presentation/module_square.svg)

[Programming](#programming-blocks) | [Power supply](#power-supply-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Clock](#clock-blocks) | [Connector](#connector-blocks) | [Memory](#memory-blocks) | [Protection](#protection-blocks)

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5f6f15&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [sparkfun](../../navigation/functional_block/programming/reset/sparkfun/README.md) / [spar_5f6f15](../../navigation/functional_block/programming/reset/sparkfun/spar_5f6f15/README.md) | [R2 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B14 · Isp](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5f6f15&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [isp](../../navigation/functional_block/programming/isp/README.md) / [sparkfun](../../navigation/functional_block/programming/isp/sparkfun/README.md) / [spar_5f6f15](../../navigation/functional_block/programming/isp/sparkfun/spar_5f6f15/README.md) | J2 ISP (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Input FET](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5f6f15&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [mosfet](../../navigation/functional_block/power_supply/mosfet/README.md) / [sparkfun](../../navigation/functional_block/power_supply/mosfet/sparkfun/README.md) / [spar_5f6f15](../../navigation/functional_block/power_supply/mosfet/sparkfun/spar_5f6f15/README.md) | Q3 2.5A/30V/105mΩ (unmatched) · [D5 3.6V](https://oom.lt/electronic_diode_zener_sod_323) (candidate) · [R3 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B13 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5f6f15&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_5f6f15](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_5f6f15/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5f6f15&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_5f6f15](../../navigation/functional_block/indicator/activity/sparkfun/spar_5f6f15/README.md) | [D1 BLUE](https://oom.lt/electronic_led_0603_blue) · [R1 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5f6f15&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_5f6f15_b4](../../navigation/functional_block/indicator/activity/sparkfun/spar_5f6f15_b4/README.md) | [D3 GREEN](https://oom.lt/electronic_led_0603_green) · [R6 330](https://oom.lt/electronic_resistor_0603_330_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · ATMEGA328P_TQFP](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5f6f15&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega328](../../navigation/functional_block/controller/microcontroller/atmega328/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/atmega328/sparkfun/README.md) / [spar_5f6f15](../../navigation/functional_block/controller/microcontroller/atmega328/sparkfun/spar_5f6f15/README.md) | U1 ATMEGA328P_TQFP (unmatched) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Resonator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5f6f15&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [resonator](../../navigation/functional_block/clock/resonator/README.md) / [sparkfun](../../navigation/functional_block/clock/resonator/sparkfun/README.md) / [spar_5f6f15](../../navigation/functional_block/clock/resonator/sparkfun/spar_5f6f15/README.md) | Q1 16MHZ (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5f6f15&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_5f6f15](../../navigation/functional_block/connector/contact/sparkfun/spar_5f6f15/README.md) | J5 GATORGATOR_MINI (unmatched) |
| [B8 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5f6f15&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_c5865a_b14](../../navigation/functional_block/connector/contact/sparkfun/spar_c5865a_b14/README.md) | J6 GATORGATOR_MINI (unmatched) |
| [B9 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5f6f15&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_5f6f15_b9](../../navigation/functional_block/connector/contact/sparkfun/spar_5f6f15_b9/README.md) | J7 GATORGATOR_MINI (unmatched) |
| [B10 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5f6f15&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_5f6f15_b10](../../navigation/functional_block/connector/contact/sparkfun/spar_5f6f15_b10/README.md) | J8 GATORGATOR_MINI (unmatched) |
| [B11 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5f6f15&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_5f6f15_b11](../../navigation/functional_block/connector/contact/sparkfun/spar_5f6f15_b11/README.md) | J9 GATORGATOR_MINI (unmatched) |

### Memory blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Removable](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5f6f15&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [sparkfun](../../navigation/functional_block/memory/removable/sparkfun/README.md) / [spar_5f6f15](../../navigation/functional_block/memory/removable/sparkfun/spar_5f6f15/README.md) | U3 microSD Socket (unmatched) |

### Protection blocks

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Zener](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5f6f15&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [zener](../../navigation/functional_block/protection/zener/README.md) / [sparkfun](../../navigation/functional_block/protection/zener/sparkfun/README.md) / [spar_5f6f15](../../navigation/functional_block/protection/zener/sparkfun/spar_5f6f15/README.md) | [D2 3.6V](https://oom.lt/electronic_diode_zener_sod_323) (candidate) |
| [B16 · Zener](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5f6f15&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [zener](../../navigation/functional_block/protection/zener/README.md) / [sparkfun](../../navigation/functional_block/protection/zener/sparkfun/README.md) / [spar_5f6f15_b16](../../navigation/functional_block/protection/zener/sparkfun/spar_5f6f15_b16/README.md) | [D4 3.6V](https://oom.lt/electronic_diode_zener_sod_323) (candidate) |
| [B17 · Zener](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5f6f15&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [zener](../../navigation/functional_block/protection/zener/README.md) / [sparkfun](../../navigation/functional_block/protection/zener/sparkfun/README.md) / [spar_5f6f15_b17](../../navigation/functional_block/protection/zener/sparkfun/spar_5f6f15_b17/README.md) | [D6 3.6V](https://oom.lt/electronic_diode_zener_sod_323) (candidate) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J5, J8 and J9 take DTR, RXI and TXO with individual clamps. J2 exposes SPI and reset, shared with the SD bus. J7 reaches Q3 ahead of the local supply.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

17 blocks · 85 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
