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

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [micromod](../../navigation/board_pattern/mcu_breakout/micromod/README.md) / [sparkfun](../../navigation/board_pattern/mcu_breakout/micromod/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Micro Mod Processor STM32 WB5 MMG modules">](oomp_normalized/presentation/module_square.svg)

[Programming](#programming-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Analog](#analog-blocks) | [Connector](#connector-blocks) | [Memory](#memory-blocks) | [Power supply](#power-supply-blocks) | [Protection](#protection-blocks) | [Test](#test-blocks)

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Boot control](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=169557&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [boot](../../navigation/functional_block/programming/boot/README.md) / [sparkfun](../../navigation/functional_block/programming/boot/sparkfun/README.md) / [spar_169557](../../navigation/functional_block/programming/boot/sparkfun/spar_169557/README.md) | Q1 20V/4.2A/52mΩ/1.4W (unmatched) · [R2 100k](https://oom.lt/electronic_resistor_0402_100000_ohm) · [R1 100k](https://oom.lt/electronic_resistor_0402_100000_ohm) |
| [B8 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=169557&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [sparkfun](../../navigation/functional_block/programming/reset/sparkfun/README.md) / [spar_169557](../../navigation/functional_block/programming/reset/sparkfun/spar_169557/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=169557&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_169557](../../navigation/functional_block/indicator/activity/sparkfun/spar_169557/README.md) | [D2 BLUE](https://oom.lt/electronic_led_0603_blue) · [R3 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · STM32WB5MMG](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=169557&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [stm32wb5mmg](../../navigation/functional_block/controller/microcontroller/stm32wb5mmg/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/stm32wb5mmg/sparkfun/README.md) / [spar_169557](../../navigation/functional_block/controller/microcontroller/stm32wb5mmg/sparkfun/spar_169557/README.md) | U1 STM32WB5MMG (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=169557&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [sparkfun](../../navigation/functional_block/analog/diode/sparkfun/README.md) / [spar_169557](../../navigation/functional_block/analog/diode/sparkfun/spar_169557/README.md) | [D1 120mA/40V/370mV](https://oom.lt/electronic_diode_schottky_sod_523) (candidate) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Micromod](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=169557&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [micromod](../../navigation/functional_block/connector/micromod/README.md) / [sparkfun](../../navigation/functional_block/connector/micromod/sparkfun/README.md) / [spar_169557](../../navigation/functional_block/connector/micromod/sparkfun/spar_169557/README.md) | J1 MICROMOD-2222 (unmatched) |

### Memory blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Flash](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=169557&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [flash](../../navigation/functional_block/memory/flash/README.md) / [sparkfun](../../navigation/functional_block/memory/flash/sparkfun/README.md) / [spar_169557](../../navigation/functional_block/memory/flash/sparkfun/spar_169557/README.md) | U2 W25QXX128MBIT-6X5 (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=169557&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_169557](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_169557/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

### Protection blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Transient suppression](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=169557&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [transient_suppression](../../navigation/functional_block/protection/transient_suppression/README.md) / [sparkfun](../../navigation/functional_block/protection/transient_suppression/sparkfun/README.md) / [spar_169557](../../navigation/functional_block/protection/transient_suppression/sparkfun/spar_169557/README.md) | D3 PRTR5V0U2F (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=169557&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_169557](../../navigation/functional_block/test/contact/sparkfun/spar_169557/README.md) | TP1 TEST-POINT3 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J1 exposes SWD, reset, two I2C pairs, serial, audio, USB and SPI. QSPI remains on the flash. TP1 probes BOOT0 after the BOOT transistor. D3 sits between USB pairs.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

10 blocks · 187 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
