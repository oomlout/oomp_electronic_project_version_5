# Hardware/MicroMod-RP2040-ProcessorBoard

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sparkfun_micro_mod_processor_rp2040_micro_mod_rp2040_processor_board_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **27 of 31 eligible references (87.1%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 57 other references. The PCB contains 47 footprints. The last render placed 26 component models. Check model coverage for U3, Y1, J1, U2, U1.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3, C4, C15 | 4 | [`electronic_capacitor_0402_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C5, C6, C7, C8, C9, C10, C12, C14, C29 | 10 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C11, C13 | 2 | [`electronic_capacitor_0402_15_pico_farad`](https://oom.lt/electronic_capacitor_0402_15_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D2 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R8, R9, R18 | 4 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2 | 1 | [`electronic_resistor_0402_200_ohm`](https://oom.lt/electronic_resistor_0402_200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4, R5 | 2 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R10, R11 | 2 | [`electronic_resistor_0402_27_ohm`](https://oom.lt/electronic_resistor_0402_27_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U3 | 1 | [`electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040`](https://oom.lt/electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | MICROMOD-2222 | M.2-CARD-E-22 | No supported OOMP component family could be inferred. |
| U1 | W25QXX128MBIT | WSON-8-6X5-SKINNY_CENTERPAD | No supported OOMP component family could be inferred. |
| U2 | FSUSB30MUX_MSOP10 | MSOP10 | No supported OOMP component family could be inferred. |
| Y1 | 12MHz | CRYSTAL-SMD-2X2.5MM | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/MicroMod_Processor-RP2040)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73492a) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_micro_mod_processor_rp2040_micro_mod_rp2040_processor_board_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu](../../navigation/board_pattern/mcu/README.md) / [rp2040](../../navigation/board_pattern/mcu/rp2040/README.md) / [example_0013](../board_pattern_mcu_rp2040/example/example_0013/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Micro Mod RP2040 Processor Board modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²S](../interface_audio_i2s/example/example_0018/README.md) · [I²C](../interface_digital_i2c/example/example_0467/README.md) · [SPI](../interface_digital_spi/example/example_0206/README.md) · [UART](../interface_digital_uart/example/example_0244/README.md) · [USB data](../interface_digital_usb/example/example_0167/README.md) · [SWD](../interface_programming_swd/example/example_0064/README.md) |
| [Form factor](../form_factor/README.md) | [MicroMod processor](../form_factor_micromod_processor/example/example_0004/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0364/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0408/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0420/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Activity](#circuit-1) | [Microcontroller](#circuit-2) | [Capacitor](#circuit-3) | [Rail bias](#circuit-4) | [Resistor](#circuit-5) | [Crystal](#circuit-6) | [Card edge](#circuit-7) | [Usb switch](#circuit-8) | [Flash](#circuit-9) | [3.3V rail bypass](#circuit-10)

<a name="circuit-1"></a>
### Activity · D2 · BLUE

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Activity · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73492a&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0614](../functional_block_indicator_activity/example/example_0614/README.md) | [D2 BLUE](https://oom.lt/electronic_led_0603_blue) · [R1 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) |

<a name="circuit-2"></a>
### Microcontroller · U3 · RP2040

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Microcontroller · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73492a&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [rp2040](../../navigation/functional_block/controller/microcontroller/rp2040/README.md) / [example_0022](../functional_block_controller_microcontroller_rp2040/example/example_0022/README.md)<br>↳ Local bypass · C29 0.1uF · 3.3V to GND (inferred, 1.40 mm)<br>↳ Local bypass · C4 2.2uF · 3.3V to GND (inferred, 1.14 mm)<br>↳ Local bypass · C5 0.1uF · 3.3V to GND (inferred, 1.08 mm)<br>↳ Local bypass · C6 0.1uF · 3.3V to GND (inferred, 1.06 mm)<br>↳ Local bypass · C7 0.1uF · 3.3V to GND (inferred, 1.36 mm)<br>↳ Local bypass · C8 0.1uF · 3.3V to GND (inferred, 1.95 mm)<br>↳ Local bypass · C9 0.1uF · 3.3V to GND | [U3 RP2040](https://oom.lt/electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040) · [C12 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C14 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C9 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C3 2.2uF](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) |
| [B20 · Local bypass for U3 (inferred) · C29](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73492a&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1149](../functional_block_power_supply_bypass/example/example_1149/README.md) | [C29 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B26 · Local bypass for U3 (inferred) · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73492a&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1150](../functional_block_power_supply_bypass/example/example_1150/README.md) | [C4 2.2uF](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) |
| [B21 · Local bypass for U3 (inferred) · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73492a&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1149](../functional_block_power_supply_bypass/example/example_1149/README.md) | [C5 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B22 · Local bypass for U3 (inferred) · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73492a&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1149](../functional_block_power_supply_bypass/example/example_1149/README.md) | [C6 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B23 · Local bypass for U3 (inferred) · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73492a&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1149](../functional_block_power_supply_bypass/example/example_1149/README.md) | [C7 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B24 · Local bypass for U3 (inferred) · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73492a&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1149](../functional_block_power_supply_bypass/example/example_1149/README.md) | [C8 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-3"></a>
### Capacitor · 2 × 15pF · 2.2uF

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Capacitor · C11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73492a&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1195](../functional_block_analog_capacitor/example/example_1195/README.md) | [C11 15pF](https://oom.lt/electronic_capacitor_0402_15_pico_farad) |
| [B4 · Capacitor · C13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73492a&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1196](../functional_block_analog_capacitor/example/example_1196/README.md) | [C13 15pF](https://oom.lt/electronic_capacitor_0402_15_pico_farad) |
| [B5 · Capacitor · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73492a&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1197](../functional_block_analog_capacitor/example/example_1197/README.md) | [C1 2.2uF](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) |

<a name="circuit-4"></a>
### Rail bias · 2 × 10k · 200OHM-0402T-1/16W-1%

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Rail bias · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73492a&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1420](../functional_block_analog_rail_bias/example/example_1420/README.md) | [R4 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B7 · Rail bias · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73492a&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1421](../functional_block_analog_rail_bias/example/example_1421/README.md) | [R5 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B8 · Rail bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73492a&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1422](../functional_block_analog_rail_bias/example/example_1422/README.md) | [R2 200OHM-0402T-1/16W-1%](https://oom.lt/electronic_resistor_0402_200_ohm) |

<a name="circuit-5"></a>
### Resistor · 3 × 1k · 2 × 27

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Resistor · R18](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73492a&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0845](../functional_block_analog_resistor/example/example_0845/README.md) | [R18 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) |
| [B10 · Resistor · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73492a&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0846](../functional_block_analog_resistor/example/example_0846/README.md) | [R8 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) |
| [B11 · Resistor · R9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73492a&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0847](../functional_block_analog_resistor/example/example_0847/README.md) | [R9 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) |
| [B12 · Resistor · R10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73492a&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0848](../functional_block_analog_resistor/example/example_0848/README.md) | [R10 27](https://oom.lt/electronic_resistor_0402_27_ohm) |
| [B13 · Resistor · R11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73492a&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0849](../functional_block_analog_resistor/example/example_0849/README.md) | [R11 27](https://oom.lt/electronic_resistor_0402_27_ohm) |

<a name="circuit-6"></a>
### Crystal · Y1 · 12MHz

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Crystal · Y1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73492a&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0125](../functional_block_clock_crystal/example/example_0125/README.md) | Y1 12MHz (unmatched) |

<a name="circuit-7"></a>
### Card edge · J1 · MICROMOD-2222

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Card edge · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73492a&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [card_edge](../../navigation/functional_block/connector/card_edge/README.md) / [example_0003](../functional_block_connector_card_edge/example/example_0003/README.md) | J1 MICROMOD-2222 (unmatched) |

<a name="circuit-8"></a>
### Usb switch · U2 · FSUSB30MUX_MSOP10

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Usb switch · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73492a&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [interface](../../navigation/functional_block/interface/README.md) / [usb_switch](../../navigation/functional_block/interface/usb_switch/README.md) / [example_0002](../functional_block_interface_usb_switch/example/example_0002/README.md)<br>↳ Local bypass · C2 0.1uF · 3.3V to GND (inferred, 1.82 mm) | U2 FSUSB30MUX_MSOP10 (unmatched) |
| [B19 · Local bypass for U2 (inferred) · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73492a&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1149](../functional_block_power_supply_bypass/example/example_1149/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-9"></a>
### Flash · U1 · W25QXX128MBIT

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Flash · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73492a&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [flash](../../navigation/functional_block/memory/flash/README.md) / [example_0047](../functional_block_memory_flash/example/example_0047/README.md) | U1 W25QXX128MBIT (unmatched) |

<a name="circuit-10"></a>
### 3.3V rail bypass · 0.1uF · 2.2uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B18 · 3.3V rail bypass · C10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73492a&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1149](../functional_block_power_supply_bypass/example/example_1149/README.md) | [C10 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B25 · 3.3V rail bypass · C15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73492a&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1150](../functional_block_power_supply_bypass/example/example_1150/README.md) | [C15 2.2uF](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

USB_MUX_SIG selects the host or device data pair through U2. Check the selected role on the MicroMod edge.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

26 blocks · 199 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
