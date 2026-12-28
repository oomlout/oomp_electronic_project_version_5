# Hardware/MicroMod_SAMD51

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

OOMP matched **17 of 22 eligible references (77.3%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 31 other references. The PCB contains 36 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0402_15_pico_farad`](https://oom.lt/electronic_capacitor_0402_15_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C5, C6, C7, C9, C10 | 6 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C8 | 2 | [`electronic_capacitor_0402_10_micro_farad`](https://oom.lt/electronic_capacitor_0402_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C11 | 1 | [`electronic_capacitor_0402_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3 | 2 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0402_100000_ohm`](https://oom.lt/electronic_resistor_0402_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Y1 | 1 | [`electronic_crystal_3215_surface_mount_2_pin_32_768_khz_12_5_pf`](https://oom.lt/electronic_crystal_3215_surface_mount_2_pin_32_768_khz_12_5_pf) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D3 | 1A/23V/620mV | SOD-323 | Component family was inferred, but package size was not. |
| J2 | MICROMOD-2222 | M.2-CARD-E-22 | No supported OOMP component family could be inferred. |
| L1 | 30Ω | 0402-TIGHT | The component value could not be normalized into an OOMP ID. |
| U1 | W25QXX128MBIT-6X5-NO_CENTER | WSON-8-6X5-NO_CENTERPAD | No supported OOMP component family could be inferred. |
| U2 | ATSAMD51J20A-A | TQFP64 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/MicroMod_Processor_Board-SAMD51)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c9570e) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_micro_mod_processor_board_samd51_micro_mod_samd51_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [micromod](../../navigation/board_pattern/mcu_breakout/micromod/README.md) / [example_0007](../board_pattern_mcu_breakout_micromod/example/example_0007/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Micro Mod SAMD51 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0822/README.md) · [SPI](../interface_digital_spi/example/example_0361/README.md) · [UART](../interface_digital_uart/example/example_0422/README.md) · [USB data](../interface_digital_usb/example/example_0292/README.md) · [SWD](../interface_programming_swd/example/example_0124/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0663/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0741/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0734/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0292/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Activity](#circuit-1) | [Microcontroller](#circuit-2) | [Capacitor](#circuit-3) | [Diode](#circuit-4) | [Rail bias](#circuit-5) | [Crystal](#circuit-6) | [Card edge](#circuit-7) | [Flash](#circuit-8) | [Ferrite](#circuit-9) | [Reset bias](#circuit-10)

<a name="circuit-1"></a>
### Activity · D1 · BLUE

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Activity · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c9570e&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0855](../functional_block_indicator_activity/example/example_0855/README.md) | [D1 BLUE](https://oom.lt/electronic_led_0603_blue) · [R3 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) |

<a name="circuit-2"></a>
### Microcontroller · U2 · ATSAMD51J20A-A

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Microcontroller · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c9570e&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atsamd51j20aa](../../navigation/functional_block/controller/microcontroller/atsamd51j20aa/README.md) / [example_0002](../functional_block_controller_microcontroller_atsamd51j20aa/example/example_0002/README.md)<br>↳ Local bypass · C3 0.1uF · 3.3V to GND (inferred, 1.30 mm)<br>↳ Local bypass · C5 0.1uF · 3.3V to GND (inferred, 1.16 mm)<br>↳ Local bypass · C6 0.1uF · 3.3V to GND (inferred, 1.96 mm)<br>↳ Local bypass · C7 0.1uF · 3.3V to GND (inferred, 1.29 mm) | U2 ATSAMD51J20A-A (unmatched) · [C10 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C11 4.7uF](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) |
| [B13 · Local bypass for U2 (inferred) · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c9570e&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0970](../functional_block_power_supply_bypass/example/example_0970/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B14 · Local bypass for U2 (inferred) · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c9570e&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0970](../functional_block_power_supply_bypass/example/example_0970/README.md) | [C5 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B15 · Local bypass for U2 (inferred) · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c9570e&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0970](../functional_block_power_supply_bypass/example/example_0970/README.md) | [C6 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B16 · Local bypass for U2 (inferred) · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c9570e&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0970](../functional_block_power_supply_bypass/example/example_0970/README.md) | [C7 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-3"></a>
### Capacitor · 2 × 10uF · 2 × 15pF

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Capacitor · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c9570e&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1580](../functional_block_analog_capacitor/example/example_1580/README.md) | [C4 10uF](https://oom.lt/electronic_capacitor_0402_10_micro_farad) |
| [B4 · Capacitor · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c9570e&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1580](../functional_block_analog_capacitor/example/example_1580/README.md) | [C8 10uF](https://oom.lt/electronic_capacitor_0402_10_micro_farad) |
| [B5 · Capacitor · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c9570e&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1581](../functional_block_analog_capacitor/example/example_1581/README.md) | [C1 15pF](https://oom.lt/electronic_capacitor_0402_15_pico_farad) |
| [B6 · Capacitor · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c9570e&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1582](../functional_block_analog_capacitor/example/example_1582/README.md) | [C2 15pF](https://oom.lt/electronic_capacitor_0402_15_pico_farad) |

<a name="circuit-4"></a>
### Diode · D3 · 1A/23V/620mV

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Diode · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c9570e&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0560](../functional_block_analog_diode/example/example_0560/README.md) | D3 1A/23V/620mV (unmatched) |

<a name="circuit-5"></a>
### Rail bias · 100k · 1k

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Rail bias · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c9570e&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1874](../functional_block_analog_rail_bias/example/example_1874/README.md) | [R4 100k](https://oom.lt/electronic_resistor_0402_100000_ohm) |
| [B9 · Rail bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c9570e&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1875](../functional_block_analog_rail_bias/example/example_1875/README.md) | [R2 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) |

<a name="circuit-6"></a>
### Crystal · Y1 · 32.768kHz

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Crystal · Y1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c9570e&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0177](../functional_block_clock_crystal/example/example_0177/README.md) | [Y1 32.768kHz](https://oom.lt/electronic_crystal_3215_surface_mount_2_pin_32_768_khz_12_5_pf) |

<a name="circuit-7"></a>
### Card edge · J2 · MICROMOD-2222

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Card edge · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c9570e&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [card_edge](../../navigation/functional_block/connector/card_edge/README.md) / [example_0006](../functional_block_connector_card_edge/example/example_0006/README.md) | J2 MICROMOD-2222 (unmatched) |

<a name="circuit-8"></a>
### Flash · U1 · W25QXX128MBIT-6X5-NO_CENTER

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Flash · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c9570e&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [flash](../../navigation/functional_block/memory/flash/README.md) / [example_0062](../functional_block_memory_flash/example/example_0062/README.md)<br>↳ Local bypass · C9 0.1uF · 3.3V to GND (inferred, 1.52 mm) | U1 W25QXX128MBIT-6X5-NO_CENTER (unmatched) |
| [B17 · Local bypass for U1 (inferred) · C9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c9570e&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0970](../functional_block_power_supply_bypass/example/example_0970/README.md) | [C9 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-9"></a>
### Ferrite · L1 · 30Ω

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Ferrite · L1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c9570e&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [ferrite](../../navigation/functional_block/power_supply/ferrite/README.md) / [example_0156](../functional_block_power_supply_ferrite/example/example_0156/README.md) | L1 30Ω (unmatched) |

<a name="circuit-10"></a>
### Reset bias · R1 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Reset bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c9570e&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0161](../functional_block_programming_reset_bias/example/example_0161/README.md) | [R1 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Flash uses CIPO1, COPI1, SCK1 and CS1. J2 is the MicroMod card edge.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

19 blocks · 180 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
