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

OOMP matched **9 of 16 eligible references (56.2%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 44 other references. The PCB contains 46 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2, C3 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q3 | 1 | [`electronic_transistor_sot_23_mosfet_p_channel_enhancement_mode_30_volt_diodes_incorporated_dmg2307l_7`](https://oom.lt/electronic_transistor_sot_23_mosfet_p_channel_enhancement_mode_30_volt_diodes_incorporated_dmg2307l_7) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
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
| U1 | ATMEGA328P_TQFP | TQFP32-08 | No supported OOMP component family could be inferred. |
| U3 | microSD Socket | MICROSD_1_1 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/gator_log)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5f6f15) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_gator_log_gator_log_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [data_logger](../../navigation/board_pattern/data_logger/README.md) / [example_0006](../board_pattern_data_logger/example/example_0006/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Gator Log modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [SPI](../interface_digital_spi/example/example_0173/README.md) · [UART](../interface_digital_uart/example/example_0202/README.md) · [In-system programming](../interface_programming_isp/example/example_0016/README.md) |
| [Connector standard](../connector_standard/README.md) | [AVR ISP](../connector_standard_programming_avr_isp/example/example_0016/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0305/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0342/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0134/README.md) |

[Reset](#circuit-1) | [MOSFET](#circuit-2) | [Activity](#circuit-3) | [Microcontroller](#circuit-4) | [Resonator](#circuit-5) | [Contact](#circuit-6) | [Removable](#circuit-7) | [3.3V rail bypass](#circuit-8) | [Isp](#circuit-9) | [Zener](#circuit-10)

<a name="circuit-1"></a>
### Reset · R2 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reset · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5f6f15&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0151](../functional_block_programming_reset/example/example_0151/README.md) | [R2 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-2"></a>
### MOSFET · Q3 · 2.5A/30V/105mΩ

| Circuit and taxonomy | Components |
|---|---|
| [B2 · MOSFET · Q3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5f6f15&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [mosfet](../../navigation/functional_block/power_supply/mosfet/README.md) / [example_0007](../functional_block_power_supply_mosfet/example/example_0007/README.md) | [Q3 2.5A/30V/105mΩ](https://oom.lt/electronic_transistor_sot_23_mosfet_p_channel_enhancement_mode_30_volt_diodes_incorporated_dmg2307l_7) · D5 3.6V (unmatched) · [R3 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-3"></a>
### Activity · BLUE · GREEN

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Activity · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5f6f15&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0574](../functional_block_indicator_activity/example/example_0574/README.md) | [D1 BLUE](https://oom.lt/electronic_led_0603_blue) · [R1 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B4 · Activity · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5f6f15&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0575](../functional_block_indicator_activity/example/example_0575/README.md) | [D3 GREEN](https://oom.lt/electronic_led_0603_green) · [R6 330](https://oom.lt/electronic_resistor_0603_330_ohm) |

<a name="circuit-4"></a>
### Microcontroller · U1 · ATMEGA328P_TQFP

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Microcontroller · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5f6f15&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega328](../../navigation/functional_block/controller/microcontroller/atmega328/README.md) / [example_0022](../functional_block_controller_microcontroller_atmega328/example/example_0022/README.md) | U1 ATMEGA328P_TQFP (unmatched) |

<a name="circuit-5"></a>
### Resonator · Q1 · 16MHZ

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Resonator · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5f6f15&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [resonator](../../navigation/functional_block/clock/resonator/README.md) / [example_0027](../functional_block_clock_resonator/example/example_0027/README.md) | Q1 16MHZ (unmatched) |

<a name="circuit-6"></a>
### Contact · 5 × GATORGATOR_MINI

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Contact · J5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5f6f15&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0180](../functional_block_connector_contact/example/example_0180/README.md) | J5 GATORGATOR_MINI (unmatched) |
| [B8 · Contact · J6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5f6f15&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0398](../functional_block_connector_contact/example/example_0398/README.md) | J6 GATORGATOR_MINI (unmatched) |
| [B9 · Contact · J7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5f6f15&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0183](../functional_block_connector_contact/example/example_0183/README.md) | J7 GATORGATOR_MINI (unmatched) |
| [B10 · Contact · J8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5f6f15&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0181](../functional_block_connector_contact/example/example_0181/README.md) | J8 GATORGATOR_MINI (unmatched) |
| [B11 · Contact · J9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5f6f15&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0182](../functional_block_connector_contact/example/example_0182/README.md) | J9 GATORGATOR_MINI (unmatched) |

<a name="circuit-7"></a>
### Removable · U3 · microSD Socket

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Removable · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5f6f15&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [example_0076](../functional_block_memory_removable/example/example_0076/README.md) | U3 microSD Socket (unmatched) |

<a name="circuit-8"></a>
### 3.3V rail bypass · C3 · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B13 · 3.3V rail bypass · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5f6f15&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1108](../functional_block_power_supply_bypass/example/example_1108/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-9"></a>
### Isp · J2 · ISP

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Isp · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5f6f15&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [isp](../../navigation/functional_block/programming/isp/README.md) / [example_0015](../functional_block_programming_isp/example/example_0015/README.md) | J2 ISP (unmatched) |

<a name="circuit-10"></a>
### Zener · 3 × 3.6V

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Zener · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5f6f15&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [zener](../../navigation/functional_block/protection/zener/README.md) / [example_0004](../functional_block_protection_zener/example/example_0004/README.md) | D2 3.6V (unmatched) |
| [B16 · Zener · D4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5f6f15&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [zener](../../navigation/functional_block/protection/zener/README.md) / [example_0005](../functional_block_protection_zener/example/example_0005/README.md) | D4 3.6V (unmatched) |
| [B17 · Zener · D6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5f6f15&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [zener](../../navigation/functional_block/protection/zener/README.md) / [example_0006](../functional_block_protection_zener/example/example_0006/README.md) | D6 3.6V (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J5, J8 and J9 take DTR, RXI and TXO with individual clamps. J2 exposes SPI and reset, shared with the SD bus. J7 reaches Q3 ahead of the local supply.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

17 blocks · 85 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
