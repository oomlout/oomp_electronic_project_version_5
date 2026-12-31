# design_blocks/Espressif.kicad_blocks/Minimal P4 V3.kicad_block/Minimal P4 V3

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_kicad_libraries_minimal_p4_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

[![Studio render of the populated PCB](oomp_normalized/presentation/previews/pcb_studio.webp)](oomp_normalized/presentation/images/pcb_studio.png)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board |
| :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) |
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

OOMP matched **40 of 45 eligible references (88.9%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 40 other references. The PCB contains 45 footprints. The last render placed 38 component models. Check model coverage for U2, U1, U3, Y1, L1, R2, R1.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C42 | 2 | [`electronic_capacitor_0402_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2 | 1 | [`electronic_capacitor_0402_22_pico_farad`](https://oom.lt/electronic_capacitor_0402_22_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3 | 1 | [`electronic_capacitor_0603_22_micro_farad`](https://oom.lt/electronic_capacitor_0603_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C4, C5 | 2 | [`electronic_capacitor_0402_12_pico_farad`](https://oom.lt/electronic_capacitor_0402_12_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C6, C7, C8, C9, C12, C13, C15, C16, C21, C23, C24, C25, C26, C31, C32, C33, C40 | 17 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C11, C14, C20, C28 | 4 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C17, C18, C27, C29, C30 | 5 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C41 | 1 | [`electronic_capacitor_0402_10_nano_farad`](https://oom.lt/electronic_capacitor_0402_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2 | 2 | [`electronic_resistor_0402_499000_ohm`](https://oom.lt/electronic_resistor_0402_499000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | unmatched |
| R3, R4, R39 | 3 | [`electronic_resistor_0402_0_ohm`](https://oom.lt/electronic_resistor_0402_0_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R28, R200 | 2 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| L1 | 2.2uH | Inductor_SMD:L_1008_2520Metric | Component family was inferred, but package size was not. |
| U1 | TLV62569DBV | Package_TO_SOT_SMD:SOT-23-5 | No supported OOMP component family could be inferred. |
| U2 | ~ | Espressif:ESP32-P4 | No supported OOMP component family could be inferred. |
| U3 | W25Q128JVS | Package_SON:WSON-8-1EP_6x5mm_P1.27mm_EP3.4x4.3mm | No supported OOMP component family could be inferred. |
| Y1 | 40MHz(+-10 ppm) C501798 | Crystal:Crystal_SMD_2016-4Pin_2.0x1.6mm | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/kicad-libraries)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_kicad_libraries_minimal_p4_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu](../../navigation/board_pattern/mcu/README.md) / [example_0005](../board_pattern_mcu/example/example_0005/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Minimal P4 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [UART](../interface_digital_uart/example/example_0036/README.md) · [USB data](../interface_digital_usb/example/example_0027/README.md) |
| [Component role](../component_role/README.md) | [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0038/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0060/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0054/README.md) |

**Still to verify** · Keep the block local to its source sheet. Require an actual host design for board boundaries and external wiring.

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[+3.3V rail bypass](#circuit-1) | [/VDD_HP rail bypass](#circuit-2) | [/VDD_FLASH rail bypass](#circuit-3) | [Capacitor](#circuit-4) | [Inductor](#circuit-5) | [Rail bias](#circuit-6) | [Resistor](#circuit-7) | [Switching converter](#circuit-8) | [Microcontroller](#circuit-9) | [Flash](#circuit-10) | [Crystal](#circuit-11)

<a name="circuit-1"></a>
### +3.3V rail bypass · 2 × 0.1uF · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · +3.3V rail bypass · C11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0066](../functional_block_power_supply_bypass/example/example_0066/README.md) | [C11 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |
| [B7 · +3.3V rail bypass · C23](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0069](../functional_block_power_supply_bypass/example/example_0069/README.md) | [C23 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B16 · +3.3V rail bypass · C9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0065](../functional_block_power_supply_bypass/example/example_0065/README.md) | [C9 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-2"></a>
### /VDD_HP rail bypass · 0.1uF · 22uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · /VDD_HP rail bypass · C15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0067](../functional_block_power_supply_bypass/example/example_0067/README.md) | [C15 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B11 · /VDD_HP rail bypass · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0063](../functional_block_power_supply_bypass/example/example_0063/README.md) | [C3 22uF](https://oom.lt/electronic_capacitor_0603_22_micro_farad) |

<a name="circuit-3"></a>
### /VDD_FLASH rail bypass · 1uF · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · /VDD_FLASH rail bypass · C17](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0068](../functional_block_power_supply_bypass/example/example_0068/README.md) | [C17 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B12 · /VDD_FLASH rail bypass · C32](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0064](../functional_block_power_supply_bypass/example/example_0064/README.md) | [C32 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-4"></a>
### Capacitor · 3 × 0.1uF · 2 × 1uF + 2 more

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Capacitor · C18](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0037](../functional_block_analog_capacitor/example/example_0037/README.md) | [C18 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B6 · Capacitor · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0042](../functional_block_analog_capacitor/example/example_0042/README.md) | [C2 22pF](https://oom.lt/electronic_capacitor_0402_22_pico_farad) |
| [B8 · Capacitor · C25](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0043](../functional_block_analog_capacitor/example/example_0043/README.md) | [C25 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B9 · Capacitor · C26](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0044](../functional_block_analog_capacitor/example/example_0044/README.md) | [C26 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B10 · Capacitor · C27](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0038](../functional_block_analog_capacitor/example/example_0038/README.md) | [C27 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B13 · Capacitor · C33](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0039](../functional_block_analog_capacitor/example/example_0039/README.md) | [C33 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B14 · Capacitor · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0040](../functional_block_analog_capacitor/example/example_0040/README.md) | [C4 12pF](https://oom.lt/electronic_capacitor_0402_12_pico_farad) |
| [B15 · Capacitor · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0041](../functional_block_analog_capacitor/example/example_0041/README.md) | [C5 12pF](https://oom.lt/electronic_capacitor_0402_12_pico_farad) |

<a name="circuit-5"></a>
### Inductor · L1 · 2.2uH

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Inductor · L1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [inductor](../../navigation/functional_block/power_supply/inductor/README.md) / [example_0003](../functional_block_power_supply_inductor/example/example_0003/README.md) | L1 2.2uH (unmatched) |

<a name="circuit-6"></a>
### Rail bias · 2 × 499k · 2 × 10k + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Rail bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0044](../functional_block_analog_rail_bias/example/example_0044/README.md) | [R1 499k](https://oom.lt/electronic_resistor_0402_499000_ohm) |
| [B19 · Rail bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0045](../functional_block_analog_rail_bias/example/example_0045/README.md) | [R2 499k](https://oom.lt/electronic_resistor_0402_499000_ohm) |
| [B20 · Rail bias · R200](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0046](../functional_block_analog_rail_bias/example/example_0046/README.md) | [R200 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B21 · Rail bias · R28](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0047](../functional_block_analog_rail_bias/example/example_0047/README.md) | [R28 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B23 · Rail bias · R39](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0048](../functional_block_analog_rail_bias/example/example_0048/README.md) | [R39 0](https://oom.lt/electronic_resistor_0402_0_ohm) |

<a name="circuit-7"></a>
### Resistor · 2 × 0

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Resistor · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0068](../functional_block_analog_resistor/example/example_0068/README.md) | [R3 0](https://oom.lt/electronic_resistor_0402_0_ohm) |
| [B24 · Resistor · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0069](../functional_block_analog_resistor/example/example_0069/README.md) | [R4 0](https://oom.lt/electronic_resistor_0402_0_ohm) |

<a name="circuit-8"></a>
### Switching converter · U1 · TLV62569DBV

A switching converter changes the supply voltage.

| Circuit and taxonomy | Components |
|---|---|
| [B25 · Switching converter · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [example_0001](../functional_block_power_supply_switching_converter/example/example_0001/README.md)<br>↳ Input bypass · C1 4.7uF · +3.3V to GND (inferred, 1.52 mm) | U1 TLV62569DBV (unmatched) |
| [B1 · Local bypass for U1 (inferred) · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0062](../functional_block_power_supply_bypass/example/example_0062/README.md) | [C1 4.7uF](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) |

<a name="circuit-9"></a>
### Microcontroller · U2 · ~

| Circuit and taxonomy | Components |
|---|---|
| [B26 · Microcontroller · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [example_0002](../functional_block_controller_microcontroller/example/example_0002/README.md) | U2 ~ (unmatched) · [C12 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C13 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C14 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) · [C16 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C20 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) · [C21 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C24 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C28 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) · [C29 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) · [C40 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C41 10nF](https://oom.lt/electronic_capacitor_0402_10_nano_farad) · [C42 4.7uF](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) · [C6 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C7 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C8 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-10"></a>
### Flash · U3 · W25Q128JVS

| Circuit and taxonomy | Components |
|---|---|
| [B27 · Flash · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [flash](../../navigation/functional_block/memory/flash/README.md) / [example_0002](../functional_block_memory_flash/example/example_0002/README.md)<br>↳ Local bypass · C30 1uF · /VDD_FLASH to GND<br>↳ Local bypass · C31 0.1uF · /VDD_FLASH to GND | U3 W25Q128JVS (unmatched) · [C30 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) · [C31 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-11"></a>
### Crystal · Y1 · 40MHz(+-10 ppm) C501798

| Circuit and taxonomy | Components |
|---|---|
| [B28 · Crystal · Y1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0008](../functional_block_clock_crystal/example/example_0008/README.md) | Y1 40MHz(+-10 ppm) C501798 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Minimal P4 V3 is an isolated library sheet. All 94 local groups agree, including 17 generated unconnected groups. U2 value is empty in source and ~ on PCB. Parent connections remain unknown.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

28 blocks · 204 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Keep the block local to its source sheet. Require an actual host design for board boundaries and external wiring.
<!-- catalogue-blocks:end -->
