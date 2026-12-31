# Hardware/MicroMod_STM32_Processor

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sparkfun_micro_mod_stm32_processor_micro_mod_stm32_processor_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels | Back pin labels |
| :---: | :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) | ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **23 of 28 eligible references (82.1%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 44 other references. The PCB contains 43 footprints. The last render placed 22 component models. Check model coverage for Y2, Y1, U1, J1, U3, Q1.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0402_22_pico_farad`](https://oom.lt/electronic_capacitor_0402_22_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3, C4 | 2 | [`electronic_capacitor_0402_15_pico_farad`](https://oom.lt/electronic_capacitor_0402_15_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C5, C6 | 2 | [`electronic_capacitor_0402_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C8, C11, C12, C13, C14, C15, C20 | 7 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C9 | 1 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C10 | 1 | [`electronic_capacitor_0402_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D5 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R5, R11 | 3 | [`electronic_resistor_0402_100000_ohm`](https://oom.lt/electronic_resistor_0402_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R3 | 2 | [`electronic_resistor_0402_22_ohm`](https://oom.lt/electronic_resistor_0402_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R12 | 1 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| Y2 | 1 | [`electronic_crystal_3215_surface_mount_2_pin_32_768_khz_12_5_pf`](https://oom.lt/electronic_crystal_3215_surface_mount_2_pin_32_768_khz_12_5_pf) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | MICROMOD-2222 | M.2-CARD-E-22 | No supported OOMP component family could be inferred. |
| Q1 | 20V/4.2A/52mΩ/1.4W | SOT23-3 | Component family was inferred, but package size was not. |
| U1 | STM32F405RGT6 | TQFP64 | No supported OOMP component family could be inferred. |
| U3 | W25QXX128MBIT-6X5 | WSON-8-6X5 | No supported OOMP component family could be inferred. |
| Y1 | 12MHz | CRYSTAL-SMD-5X3.2-4PAD | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/MicroMod_STM32_Processor)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d861a8) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_micro_mod_stm32_processor_micro_mod_stm32_processor_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu](../../navigation/board_pattern/mcu/README.md) / [stm32](../../navigation/board_pattern/mcu/stm32/README.md) / [example_0005](../board_pattern_mcu_stm32/example/example_0005/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Micro Mod STM32 Processor modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²S](../interface_audio_i2s/example/example_0027/README.md) · [I²C](../interface_digital_i2c/example/example_0855/README.md) · [UART](../interface_digital_uart/example/example_0448/README.md) · [USB data](../interface_digital_usb/example/example_0309/README.md) · [SWD](../interface_programming_swd/example/example_0131/README.md) |
| [Form factor](../form_factor/README.md) | [MicroMod processor](../form_factor_micromod_processor/example/example_0006/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0705/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0784/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0772/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0306/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Activity](#circuit-1) | [Microcontroller](#circuit-2) | [Capacitor](#circuit-3) | [Rail bias](#circuit-4) | [Resistor](#circuit-5) | [Transistor](#circuit-6) | [Crystal](#circuit-7) | [Card edge](#circuit-8) | [Flash](#circuit-9) | [3.3V rail bypass](#circuit-10) | [Reset bias](#circuit-11)

<a name="circuit-1"></a>
### Activity · D5 · BLUE

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Activity · D5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d861a8&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0889](../functional_block_indicator_activity/example/example_0889/README.md) | [D5 BLUE](https://oom.lt/electronic_led_0603_blue) · [R12 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) |

<a name="circuit-2"></a>
### Microcontroller · U1 · STM32F405RGT6

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Microcontroller · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d861a8&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [stm32f405rgt6](../../navigation/functional_block/controller/microcontroller/stm32f405rgt6/README.md) / [example_0002](../functional_block_controller_microcontroller_stm32f405rgt6/example/example_0002/README.md)<br>↳ Local bypass · C11 0.1uF · 3.3V to GND (inferred, 1.82 mm)<br>↳ Local bypass · C12 0.1uF · 3.3V to GND (inferred, 1.65 mm)<br>↳ Local bypass · C13 0.1uF · 3.3V to GND (inferred, 2.70 mm)<br>↳ Local bypass · C14 0.1uF · 3.3V to GND (inferred, 2.76 mm) | U1 STM32F405RGT6 (unmatched) |
| [B20 · Local bypass for U1 (inferred) · C11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d861a8&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0970](../functional_block_power_supply_bypass/example/example_0970/README.md) | [C11 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B21 · Local bypass for U1 (inferred) · C12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d861a8&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0970](../functional_block_power_supply_bypass/example/example_0970/README.md) | [C12 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B22 · Local bypass for U1 (inferred) · C13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d861a8&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0970](../functional_block_power_supply_bypass/example/example_0970/README.md) | [C13 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B23 · Local bypass for U1 (inferred) · C14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d861a8&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0970](../functional_block_power_supply_bypass/example/example_0970/README.md) | [C14 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-3"></a>
### Capacitor · 2 × 15pF · 2 × 2.2uF + 2 more

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Capacitor · C15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d861a8&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1635](../functional_block_analog_capacitor/example/example_1635/README.md) | [C15 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B4 · Capacitor · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d861a8&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1636](../functional_block_analog_capacitor/example/example_1636/README.md) | [C3 15pF](https://oom.lt/electronic_capacitor_0402_15_pico_farad) |
| [B5 · Capacitor · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d861a8&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1637](../functional_block_analog_capacitor/example/example_1637/README.md) | [C4 15pF](https://oom.lt/electronic_capacitor_0402_15_pico_farad) |
| [B6 · Capacitor · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d861a8&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1638](../functional_block_analog_capacitor/example/example_1638/README.md) | [C5 2.2uF](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) |
| [B7 · Capacitor · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d861a8&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1639](../functional_block_analog_capacitor/example/example_1639/README.md) | [C6 2.2uF](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) |
| [B8 · Capacitor · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d861a8&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1640](../functional_block_analog_capacitor/example/example_1640/README.md) | [C1 22pF](https://oom.lt/electronic_capacitor_0402_22_pico_farad) |
| [B9 · Capacitor · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d861a8&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1641](../functional_block_analog_capacitor/example/example_1641/README.md) | [C2 22pF](https://oom.lt/electronic_capacitor_0402_22_pico_farad) |

<a name="circuit-4"></a>
### Rail bias · 3 × 100k

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Rail bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d861a8&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1907](../functional_block_analog_rail_bias/example/example_1907/README.md) | [R1 100k](https://oom.lt/electronic_resistor_0402_100000_ohm) |
| [B11 · Rail bias · R11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d861a8&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1908](../functional_block_analog_rail_bias/example/example_1908/README.md) | [R11 100k](https://oom.lt/electronic_resistor_0402_100000_ohm) |
| [B12 · Rail bias · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d861a8&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1909](../functional_block_analog_rail_bias/example/example_1909/README.md) | [R5 100k](https://oom.lt/electronic_resistor_0402_100000_ohm) |

<a name="circuit-5"></a>
### Resistor · 2 × 22Ω

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Resistor · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d861a8&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1220](../functional_block_analog_resistor/example/example_1220/README.md) | [R2 22Ω](https://oom.lt/electronic_resistor_0402_22_ohm) |
| [B14 · Resistor · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d861a8&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1221](../functional_block_analog_resistor/example/example_1221/README.md) | [R3 22Ω](https://oom.lt/electronic_resistor_0402_22_ohm) |

<a name="circuit-6"></a>
### Transistor · Q1 · 20V/4.2A/52mΩ/1.4W

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Transistor · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d861a8&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [example_0311](../functional_block_analog_transistor/example/example_0311/README.md) | Q1 20V/4.2A/52mΩ/1.4W (unmatched) |

<a name="circuit-7"></a>
### Crystal · 12MHz · 32.768kHz

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Crystal · Y1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d861a8&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0179](../functional_block_clock_crystal/example/example_0179/README.md) | Y1 12MHz (unmatched) |
| [B17 · Crystal · Y2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d861a8&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0180](../functional_block_clock_crystal/example/example_0180/README.md) | [Y2 32.768kHz](https://oom.lt/electronic_crystal_3215_surface_mount_2_pin_32_768_khz_12_5_pf) |

<a name="circuit-8"></a>
### Card edge · J1 · MICROMOD-2222

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Card edge · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d861a8&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [card_edge](../../navigation/functional_block/connector/card_edge/README.md) / [example_0007](../functional_block_connector_card_edge/example/example_0007/README.md) | J1 MICROMOD-2222 (unmatched) |

<a name="circuit-9"></a>
### Flash · U3 · W25QXX128MBIT-6X5

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Flash · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d861a8&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [flash](../../navigation/functional_block/memory/flash/README.md) / [example_0063](../functional_block_memory_flash/example/example_0063/README.md) | U3 W25QXX128MBIT-6X5 (unmatched) |

<a name="circuit-10"></a>
### 3.3V rail bypass · 2 × 0.1uF · 1.0uF + 1 more

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B24 · 3.3V rail bypass · C20](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d861a8&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0970](../functional_block_power_supply_bypass/example/example_0970/README.md) | [C20 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B25 · 3.3V rail bypass · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d861a8&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0970](../functional_block_power_supply_bypass/example/example_0970/README.md) | [C8 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B26 · 3.3V rail bypass · C9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d861a8&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1363](../functional_block_power_supply_bypass/example/example_1363/README.md) | [C9 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B27 · 3.3V rail bypass · C10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d861a8&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0971](../functional_block_power_supply_bypass/example/example_0971/README.md) | [C10 4.7uF](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) |

<a name="circuit-11"></a>
### Reset bias · R4 · DNP

| Circuit and taxonomy | Components |
|---|---|
| [B28 · Reset bias · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d861a8&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0163](../functional_block_programming_reset_bias/example/example_0163/README.md) | R4 DNP (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Flash has dedicated FLASH_SCK, SDI, SDO and CS connections. R4 is DNP.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

28 blocks · 195 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
