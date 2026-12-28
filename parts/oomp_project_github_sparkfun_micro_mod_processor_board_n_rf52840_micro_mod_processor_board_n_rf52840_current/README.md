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

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [micromod](../../navigation/board_pattern/mcu_breakout/micromod/README.md) / [example_0006](../board_pattern_mcu_breakout_micromod/example/example_0006/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Micro Mod Processor Board n RF52840 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0647/README.md) · [SPI](../interface_digital_spi/example/example_0278/README.md) · [UART](../interface_digital_uart/example/example_0336/README.md) · [USB data](../interface_digital_usb/example/example_0230/README.md) · [SWD](../interface_programming_swd/example/example_0092/README.md) |
| [Form factor](../form_factor/README.md) | [MicroMod processor](../form_factor_micromod_processor/example/example_0005/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0524/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0585/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0585/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0226/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Activity](#circuit-1) | [Module](#circuit-2) | [Capacitor](#circuit-3) | [Diode](#circuit-4) | [Rail bias](#circuit-5) | [Resistor](#circuit-6) | [Crystal](#circuit-7) | [Card edge](#circuit-8) | [Flash](#circuit-9) | [Reset bias](#circuit-10)

<a name="circuit-1"></a>
### Activity · D1 · BLUE

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Activity · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a2973c&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0517](../functional_block_indicator_activity/example/example_0517/README.md) | [D1 BLUE](https://oom.lt/electronic_led_0603_blue) · [R1 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) |

<a name="circuit-2"></a>
### Module · U2 · MDBT50Q

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Module · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a2973c&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [module](../../navigation/functional_block/controller/module/README.md) / [mdbt50q](../../navigation/functional_block/controller/module/mdbt50q/README.md) / [example_0002](../functional_block_controller_module_mdbt50q/example/example_0002/README.md)<br>↳ Local bypass · C4 10uF · 3.3V to GND<br>↳ Local bypass · C5 10uF · 3.3V to GND<br>↳ Local bypass · C6 0.1uF · 3.3V to GND (inferred, 2.59 mm) | U2 MDBT50Q (unmatched) · [C4 10uF](https://oom.lt/electronic_capacitor_0402_10_micro_farad) · [C5 10uF](https://oom.lt/electronic_capacitor_0402_10_micro_farad) |
| [B13 · Local bypass for U2 (inferred) · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a2973c&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1223](../functional_block_power_supply_bypass/example/example_1223/README.md) | [C6 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-3"></a>
### Capacitor · 2 × 15pF

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Capacitor · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a2973c&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1426](../functional_block_analog_capacitor/example/example_1426/README.md) | [C2 15pF](https://oom.lt/electronic_capacitor_0402_15_pico_farad) |
| [B4 · Capacitor · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a2973c&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1427](../functional_block_analog_capacitor/example/example_1427/README.md) | [C3 15pF](https://oom.lt/electronic_capacitor_0402_15_pico_farad) |

<a name="circuit-4"></a>
### Diode · D2 · 1A/23V/620mV

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Diode · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a2973c&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0502](../functional_block_analog_diode/example/example_0502/README.md) | D2 1A/23V/620mV (unmatched) |

<a name="circuit-5"></a>
### Rail bias · R4 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Rail bias · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a2973c&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1654](../functional_block_analog_rail_bias/example/example_1654/README.md) | [R4 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |

<a name="circuit-6"></a>
### Resistor · 2 × 27OHM

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Resistor · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a2973c&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0998](../functional_block_analog_resistor/example/example_0998/README.md) | [R2 27OHM](https://oom.lt/electronic_resistor_0402_27_ohm) |
| [B8 · Resistor · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a2973c&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0999](../functional_block_analog_resistor/example/example_0999/README.md) | [R3 27OHM](https://oom.lt/electronic_resistor_0402_27_ohm) |

<a name="circuit-7"></a>
### Crystal · Y1 · 32.768kHz

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Crystal · Y1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a2973c&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0156](../functional_block_clock_crystal/example/example_0156/README.md) | [Y1 32.768kHz](https://oom.lt/electronic_crystal_3215_surface_mount_2_pin_32_768_khz_12_5_pf) |

<a name="circuit-8"></a>
### Card edge · J1 · MICROMOD-2222

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Card edge · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a2973c&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [card_edge](../../navigation/functional_block/connector/card_edge/README.md) / [example_0005](../functional_block_connector_card_edge/example/example_0005/README.md) | J1 MICROMOD-2222 (unmatched) |

<a name="circuit-9"></a>
### Flash · U1 · W25QXX128MBIT-6X5

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Flash · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a2973c&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [flash](../../navigation/functional_block/memory/flash/README.md) / [example_0052](../functional_block_memory_flash/example/example_0052/README.md)<br>↳ Local bypass · C1 0.1uF · 3.3V to GND (inferred, 1.10 mm) | U1 W25QXX128MBIT-6X5 (unmatched) |
| [B12 · Local bypass for U1 (inferred) · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a2973c&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1223](../functional_block_power_supply_bypass/example/example_1223/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-10"></a>
### Reset bias · R5 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Reset bias · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a2973c&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0161](../functional_block_programming_reset_bias/example/example_0161/README.md) | [R5 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Flash shares SDIO lines. Check FLASH_CS before enabling another bus device. J1 is the MicroMod card edge.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

14 blocks · 167 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
