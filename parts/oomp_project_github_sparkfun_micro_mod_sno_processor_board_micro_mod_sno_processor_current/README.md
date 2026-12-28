# Hardware/MicroMod_Sno_Processor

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

OOMP matched **23 of 29 eligible references (79.3%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 27 other references. The PCB contains 38 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2 | 1 | [`electronic_capacitor_0402_10_micro_farad`](https://oom.lt/electronic_capacitor_0402_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4, C5, C6, C7, C9, C10, C11, C12 | 9 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C8 | 1 | [`electronic_capacitor_0402_0_5_pico_farad`](https://oom.lt/electronic_capacitor_0402_0_5_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R7, R9 | 5 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5, R6 | 3 | [`electronic_resistor_0402_5100_ohm`](https://oom.lt/electronic_resistor_0402_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8 | 1 | [`electronic_resistor_0402_200_ohm`](https://oom.lt/electronic_resistor_0402_200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R10 | 1 | [`electronic_resistor_0402_22_ohm`](https://oom.lt/electronic_resistor_0402_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| RX0 | 1 | [`electronic_led_0603_yellow`](https://oom.lt/electronic_led_0603_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| STAT0 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC1 | FT230XQ | QFN16 | No supported OOMP component family could be inferred. |
| J1 | MICROMOD-2222 | M.2-CARD-E-22 | No supported OOMP component family could be inferred. |
| J2 | CORTEX_JTAG_DEBUG_PTH_NS | 2X5-PTH-1.27MM-NO_SILK | No supported OOMP component family could be inferred. |
| Q1 | 20V/0.1A | SOT-416 | Component family was inferred, but package size was not. |
| U1 | 10M08SA | UBGA_169 | No supported OOMP component family could be inferred. |
| U2 | 16MHz | SMD20X16 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/MicroMod_Sno_Processor_Board)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=278db7) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_micro_mod_sno_processor_board_micro_mod_sno_processor_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [micromod](../../navigation/board_pattern/mcu_breakout/micromod/README.md) / [example_0002](../board_pattern_mcu_breakout_micromod/example/example_0002/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Micro Mod Sno Processor modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0170/README.md) · [UART](../interface_digital_uart/example/example_0080/README.md) · [USB data](../interface_digital_usb/example/example_0057/README.md) · [JTAG](../interface_programming_jtag/example/example_0002/README.md) |
| [Form factor](../form_factor/README.md) | [MicroMod processor](../form_factor_micromod_processor/example/example_0002/README.md) |
| [Connector standard](../connector_standard/README.md) | [Cortex debug](../connector_standard_programming_cortex_debug/example/example_0009/README.md) |
| [Component role](../component_role/README.md) | [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0144/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0050/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Activity](#circuit-1) | [Fpga](#circuit-2) | [Capacitor](#circuit-3) | [Rail bias](#circuit-4) | [Resistor](#circuit-5) | [Transistor](#circuit-6) | [Oscillator](#circuit-7) | [Usb uart](#circuit-8) | [Card edge](#circuit-9) | [JTAG header](#circuit-10) | [3.3V rail bypass](#circuit-11) | [Reset bias](#circuit-12)

<a name="circuit-1"></a>
### Activity · BLUE · Yellow

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Activity · STAT0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=278db7&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0438](../functional_block_indicator_activity/example/example_0438/README.md) | [STAT0 BLUE](https://oom.lt/electronic_led_0603_blue) · [R8 200](https://oom.lt/electronic_resistor_0402_200_ohm) |
| [B2 · Activity · RX0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=278db7&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0439](../functional_block_indicator_activity/example/example_0439/README.md) | [RX0 Yellow](https://oom.lt/electronic_led_0603_yellow) · [R1 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) |

<a name="circuit-2"></a>
### Fpga · U1 · 10M08SA

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Fpga · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=278db7&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [fpga](../../navigation/functional_block/controller/fpga/README.md) / [10m08](../../navigation/functional_block/controller/fpga/10m08/README.md) / [example_0001](../functional_block_controller_fpga_10m08/example/example_0001/README.md) | U1 10M08SA (unmatched) · [C10 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C11 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C12 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C5 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-3"></a>
### Capacitor · 0.1uF · 0.5pF

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Capacitor · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=278db7&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0897](../functional_block_analog_capacitor/example/example_0897/README.md) | [C7 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B5 · Capacitor · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=278db7&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0898](../functional_block_analog_capacitor/example/example_0898/README.md) | [C8 0.5pF](https://oom.lt/electronic_capacitor_0402_0_5_pico_farad) |

<a name="circuit-4"></a>
### Rail bias · 4 × 1k · 2 × 5.1k

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Rail bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=278db7&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1021](../functional_block_analog_rail_bias/example/example_1021/README.md) | [R2 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) |
| [B7 · Rail bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=278db7&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1024](../functional_block_analog_rail_bias/example/example_1024/README.md) | [R3 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) |
| [B8 · Rail bias · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=278db7&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1025](../functional_block_analog_rail_bias/example/example_1025/README.md) | [R7 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) |
| [B9 · Rail bias · R9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=278db7&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1026](../functional_block_analog_rail_bias/example/example_1026/README.md) | [R9 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) |
| [B10 · Rail bias · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=278db7&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1022](../functional_block_analog_rail_bias/example/example_1022/README.md) | [R4 5.1k](https://oom.lt/electronic_resistor_0402_5100_ohm) |
| [B11 · Rail bias · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=278db7&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1023](../functional_block_analog_rail_bias/example/example_1023/README.md) | [R5 5.1k](https://oom.lt/electronic_resistor_0402_5100_ohm) |

<a name="circuit-5"></a>
### Resistor · R10 · 22Ω

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Resistor · R10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=278db7&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0615](../functional_block_analog_resistor/example/example_0615/README.md) | [R10 22Ω](https://oom.lt/electronic_resistor_0402_22_ohm) |

<a name="circuit-6"></a>
### Transistor · Q1 · 20V/0.1A

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Transistor · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=278db7&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [example_0182](../functional_block_analog_transistor/example/example_0182/README.md) | Q1 20V/0.1A (unmatched) |

<a name="circuit-7"></a>
### Oscillator · U2 · 16MHz

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Oscillator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=278db7&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [oscillator](../../navigation/functional_block/clock/oscillator/README.md) / [example_0005](../functional_block_clock_oscillator/example/example_0005/README.md) | U2 16MHz (unmatched) |

<a name="circuit-8"></a>
### Usb uart · IC1 · FT230XQ

A USB-to-UART bridge connects a computer to a serial data interface.

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Usb uart · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=278db7&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [ft230](../../navigation/functional_block/communication/usb_uart/ft230/README.md) / [example_0001](../functional_block_communication_usb_uart_ft230/example/example_0001/README.md)<br>↳ Local bypass · C6 0.1uF · 3.3V to GND (inferred, 2.79 mm) | IC1 FT230XQ (unmatched) |
| [B19 · Local bypass for IC1 (inferred) · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=278db7&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1149](../functional_block_power_supply_bypass/example/example_1149/README.md) | [C6 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-9"></a>
### Card edge · J1 · MICROMOD-2222

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Card edge · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=278db7&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [card_edge](../../navigation/functional_block/connector/card_edge/README.md) / [example_0001](../functional_block_connector_card_edge/example/example_0001/README.md) | J1 MICROMOD-2222 (unmatched) |

<a name="circuit-10"></a>
### JTAG header · J2 · 2 × 5 · 1.27 mm

| Circuit and taxonomy | Components |
|---|---|
| [B17 · JTAG header · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=278db7&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1583](../functional_block_connector_header/example/example_1583/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jtag](../../navigation/functional_block/connector/jtag/README.md) / [header](../../navigation/functional_block/connector/jtag/header/README.md) / [1_27_mm](../../navigation/functional_block/connector/jtag/header/1_27_mm/README.md) / [dual_row](../../navigation/functional_block/connector/jtag/header/1_27_mm/dual_row/README.md) | J2 CORTEX_JTAG_DEBUG_PTH_NS (unmatched) |

<a name="circuit-11"></a>
### 3.3V rail bypass · 2 × 0.1uF · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B18 · 3.3V rail bypass · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=278db7&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1149](../functional_block_power_supply_bypass/example/example_1149/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B20 · 3.3V rail bypass · C9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=278db7&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1149](../functional_block_power_supply_bypass/example/example_1149/README.md) | [C9 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B21 · 3.3V rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=278db7&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0999](../functional_block_power_supply_bypass/example/example_0999/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0402_10_micro_farad) |

<a name="circuit-12"></a>
### Reset bias · R6 · 5.1k

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Reset bias · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=278db7&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0094](../functional_block_programming_reset_bias/example/example_0094/README.md) | [R6 5.1k](https://oom.lt/electronic_resistor_0402_5100_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U2 supplies OSC. IC1 provides serial access. J2 exposes FPGA programming and J1 is the MicroMod card edge.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

22 blocks · 313 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J2](oomp_normalized/presentation/functional_blocks.html#B17) | FPGA programming | TCK, TMS, TDI and TDO reach U1 with 3.3V and ground. |
<!-- catalogue-blocks:end -->
