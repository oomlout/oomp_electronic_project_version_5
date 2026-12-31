# Hardware/SparkFun_FM_Tuner_Basic_Breakout

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sparkfun_fm_tuner_basic_breakout_si4703_spark_fun_fm_tuner_basic_breakout_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **17 of 20 eligible references (85.0%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 21 other references. The PCB contains 26 footprints. The last render placed 16 component models. Check model coverage for Y1, JP5, U1, L1.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2 | 1 | [`electronic_capacitor_0402_22_nano_farad`](https://oom.lt/electronic_capacitor_0402_22_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3, C4 | 2 | [`electronic_capacitor_0402_22_pico_farad`](https://oom.lt/electronic_capacitor_0402_22_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C5 | 1 | [`electronic_capacitor_0402_4_7_pico_farad`](https://oom.lt/electronic_capacitor_0402_4_7_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C6, C7 | 2 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1, R2 | 2 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R8 | 2 | [`electronic_resistor_0402_4700_ohm`](https://oom.lt/electronic_resistor_0402_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R9, R10, R11, R12 | 4 | [`electronic_resistor_0402_330_ohm`](https://oom.lt/electronic_resistor_0402_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| L1 | ferrite | C0402 | The component value could not be normalized into an OOMP ID. |
| U1 | SI4703 | SPARKFUN_SI470X | No supported OOMP component family could be inferred. |
| Y1 | 32.768kHz | CRYSTAL-32KHZ-SMD | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/FM_Tuner_Basic_Breakout-Si4703)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b26e97) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_fm_tuner_basic_breakout_si4703_spark_fun_fm_tuner_basic_breakout_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [radio](../../navigation/board_pattern/radio/README.md) / [fm](../../navigation/board_pattern/radio/fm/README.md) / [example_0005](../board_pattern_radio_fm/example/example_0005/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun FM Tuner Basic Breakout modules">](oomp_normalized/presentation/module_square.svg)

[Crystal network](#circuit-1) | [Pullups · I²C](#circuit-2) | [Capacitor](#circuit-3) | [Rail bias](#circuit-4) | [Resistor](#circuit-5) | [Radio](#circuit-6) | [Radio](#circuit-7) | [Header](#circuit-8) | [GPIO header](#circuit-9) | [VCC rail bypass](#circuit-10)

<a name="circuit-1"></a>
### Crystal network · Y1 · 32.768kHz

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Crystal network · Y1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b26e97&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal_network](../../navigation/functional_block/clock/crystal_network/README.md) / [example_0023](../functional_block_clock_crystal_network/example/example_0023/README.md) | Y1 32.768kHz (unmatched) · [C3 22pF](https://oom.lt/electronic_capacitor_0402_22_pico_farad) · [C4 22pF](https://oom.lt/electronic_capacitor_0402_22_pico_farad) |

<a name="circuit-2"></a>
### Pullups · I²C · R3 · 4.7k

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Pullups · I²C · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b26e97&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0274](../functional_block_communication_i2c_pullups/example/example_0274/README.md) | [R3 4.7k](https://oom.lt/electronic_resistor_0402_4700_ohm) · [R8 4.7k](https://oom.lt/electronic_resistor_0402_4700_ohm) |

<a name="circuit-3"></a>
### Capacitor · 2 × 1uF · 4.7pF

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Capacitor · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b26e97&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1459](../functional_block_analog_capacitor/example/example_1459/README.md) | [C6 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B4 · Capacitor · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b26e97&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1460](../functional_block_analog_capacitor/example/example_1460/README.md) | [C7 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B5 · Capacitor · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b26e97&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1461](../functional_block_analog_capacitor/example/example_1461/README.md) | [C5 4.7pF](https://oom.lt/electronic_capacitor_0402_4_7_pico_farad) |

<a name="circuit-4"></a>
### Rail bias · 2 × 10k

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Rail bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b26e97&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1712](../functional_block_analog_rail_bias/example/example_1712/README.md) | [R1 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B7 · Rail bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b26e97&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1713](../functional_block_analog_rail_bias/example/example_1713/README.md) | [R2 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |

<a name="circuit-5"></a>
### Resistor · 4 × 330

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Resistor · R10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b26e97&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1042](../functional_block_analog_resistor/example/example_1042/README.md) | [R10 330](https://oom.lt/electronic_resistor_0402_330_ohm) |
| [B9 · Resistor · R11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b26e97&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1045](../functional_block_analog_resistor/example/example_1045/README.md) | [R11 330](https://oom.lt/electronic_resistor_0402_330_ohm) |
| [B10 · Resistor · R12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b26e97&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1043](../functional_block_analog_resistor/example/example_1043/README.md) | [R12 330](https://oom.lt/electronic_resistor_0402_330_ohm) |
| [B11 · Resistor · R9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b26e97&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1044](../functional_block_analog_resistor/example/example_1044/README.md) | [R9 330](https://oom.lt/electronic_resistor_0402_330_ohm) |

<a name="circuit-6"></a>
### Radio · L1 · ferrite

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Radio · L1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b26e97&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [ferrite](../../navigation/functional_block/communication/radio/ferrite/README.md) / [example_0001](../functional_block_communication_radio_ferrite/example/example_0001/README.md) | L1 ferrite (unmatched) |

<a name="circuit-7"></a>
### Radio · U1 · SI4703

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Radio · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b26e97&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [si4703](../../navigation/functional_block/communication/radio/si4703/README.md) / [example_0002](../functional_block_communication_radio_si4703/example/example_0002/README.md) | U1 SI4703 (unmatched) |

<a name="circuit-8"></a>
### Header · JP5 · 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Header · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b26e97&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2516](../functional_block_connector_header/example/example_2516/README.md)<br>JP5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) | [JP5 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-9"></a>
### GPIO header · JP1 · 10 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B15 · GPIO header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b26e97&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2517](../functional_block_connector_header/example/example_2517/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP1 M10"](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |

<a name="circuit-10"></a>
### VCC rail bypass · 0.1uF · 22nF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B16 · VCC rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b26e97&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1388](../functional_block_power_supply_bypass/example/example_1388/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B17 · VCC rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b26e97&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1270](../functional_block_power_supply_bypass/example/example_1270/README.md) | [C2 22nF](https://oom.lt/electronic_capacitor_0402_22_nano_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Y1 supplies the reference between RCLK and GPIO3 or GPO3. L1 connects ANT to FMIP. C6 and C7 couple audio to JP1.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

17 blocks · 64 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
