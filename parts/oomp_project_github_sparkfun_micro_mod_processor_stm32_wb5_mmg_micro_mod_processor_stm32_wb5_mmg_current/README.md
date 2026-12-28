# Hardware/MicroMod_Processor_STM32WB5MMG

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

OOMP matched **6 of 12 eligible references (50.0%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 34 other references. The PCB contains 29 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0402_100000_ohm`](https://oom.lt/electronic_resistor_0402_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0402_2200_ohm`](https://oom.lt/electronic_resistor_0402_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | 120mA/40V/370mV | SOD-523 | Component family was inferred, but package size was not. |
| D3 | PRTR5V0U2F | SOT886 | Component family was inferred, but package size was not. |
| J1 | MICROMOD-2222 | M.2-CARD-E-22 | No supported OOMP component family could be inferred. |
| Q1 | 20V/4.2A/52mΩ/1.4W | SOT23-3 | Component family was inferred, but package size was not. |
| U1 | STM32WB5MMG | SIP-LGA86 | No supported OOMP component family could be inferred. |
| U2 | W25QXX128MBIT-6X5 | WSON-8-6X5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/MicroMod_Processor_STM32WB5MMG)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=169557) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_micro_mod_processor_stm32_wb5_mmg_micro_mod_processor_stm32_wb5_mmg_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [micromod](../../navigation/board_pattern/mcu_breakout/micromod/README.md) / [example_0001](../board_pattern_mcu_breakout_micromod/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Micro Mod Processor STM32 WB5 MMG modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0104/README.md) · [UART](../interface_digital_uart/example/example_0048/README.md) · [SWD](../interface_programming_swd/example/example_0015/README.md) |
| [Form factor](../form_factor/README.md) | [MicroMod processor](../form_factor_micromod_processor/example/example_0001/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0074/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0086/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0087/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Boot](#circuit-1) | [Activity](#circuit-2) | [Microcontroller](#circuit-3) | [Diode](#circuit-4) | [Micromod](#circuit-5) | [Flash](#circuit-6) | [Reset](#circuit-7) | [Transient suppression](#circuit-8) | [Test contacts](#circuit-9)

<a name="circuit-1"></a>
### Boot · Q1 · 20V/4.2A/52mΩ/1.4W

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Boot · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=169557&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [boot](../../navigation/functional_block/programming/boot/README.md) / [example_0019](../functional_block_programming_boot/example/example_0019/README.md) | Q1 20V/4.2A/52mΩ/1.4W (unmatched) · [R2 100k](https://oom.lt/electronic_resistor_0402_100000_ohm) · [R1 100k](https://oom.lt/electronic_resistor_0402_100000_ohm) |

<a name="circuit-2"></a>
### Activity · D2 · BLUE

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Activity · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=169557&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0397](../functional_block_indicator_activity/example/example_0397/README.md) | [D2 BLUE](https://oom.lt/electronic_led_0603_blue) · [R3 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) |

<a name="circuit-3"></a>
### Microcontroller · U1 · STM32WB5MMG

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Microcontroller · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=169557&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [stm32wb5mmg](../../navigation/functional_block/controller/microcontroller/stm32wb5mmg/README.md) / [example_0001](../functional_block_controller_microcontroller_stm32wb5mmg/example/example_0001/README.md) | U1 STM32WB5MMG (unmatched) |

<a name="circuit-4"></a>
### Diode · D1 · 120mA/40V/370mV

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Diode · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=169557&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0351](../functional_block_analog_diode/example/example_0351/README.md) | D1 120mA/40V/370mV (unmatched) |

<a name="circuit-5"></a>
### Micromod · J1 · MICROMOD-2222

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Micromod · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=169557&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [micromod](../../navigation/functional_block/connector/micromod/README.md) / [example_0002](../functional_block_connector_micromod/example/example_0002/README.md) | J1 MICROMOD-2222 (unmatched) |

<a name="circuit-6"></a>
### Flash · U2 · W25QXX128MBIT-6X5

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Flash · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=169557&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [flash](../../navigation/functional_block/memory/flash/README.md) / [example_0044](../functional_block_memory_flash/example/example_0044/README.md)<br>↳ Local bypass · C2 0.1uF · 3.3V to GND (inferred, 1.60 mm) | U2 W25QXX128MBIT-6X5 (unmatched) |
| [B7 · Local bypass for U2 (inferred) · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=169557&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0970](../functional_block_power_supply_bypass/example/example_0970/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-7"></a>
### Reset · C1 · 0.1uF

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Reset · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=169557&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0112](../functional_block_programming_reset/example/example_0112/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-8"></a>
### Transient suppression · D3 · PRTR5V0U2F

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Transient suppression · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=169557&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [transient_suppression](../../navigation/functional_block/protection/transient_suppression/README.md) / [example_0028](../functional_block_protection_transient_suppression/example/example_0028/README.md) | D3 PRTR5V0U2F (unmatched) |

<a name="circuit-9"></a>
### Test contacts · TP1 · TEST-POINT3

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=169557&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0562](../functional_block_test_contact/example/example_0562/README.md) | TP1 TEST-POINT3 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J1 exposes SWD, reset, two I2C pairs, serial, audio, USB and SPI. QSPI remains on the flash. TP1 probes BOOT0 after the BOOT transistor. D3 sits between USB pairs.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

10 blocks · 187 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
