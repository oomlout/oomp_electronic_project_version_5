# Hardware/SparkFun_Si4703_Eval

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sparkfun_si4703_fm_tuner_evaluation_board_spark_fun_si4703_eval_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **24 of 31 eligible references (77.4%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 26 other references. The PCB contains 38 footprints. The last render placed 24 component models. Check model coverage for U4, Y1, C8, U3, C7, U1, L1.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C6, C9 | 3 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2 | 1 | [`electronic_capacitor_0603_22_nano_farad`](https://oom.lt/electronic_capacitor_0603_22_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3, C4 | 2 | [`electronic_capacitor_0603_22_pico_farad`](https://oom.lt/electronic_capacitor_0603_22_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C5 | 1 | [`electronic_capacitor_0603_1_nano_farad`](https://oom.lt/electronic_capacitor_0603_1_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C10, C11 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| L2, L3 | 2 | [`electronic_ferrite_bead_0603_600_ohm_500_milliamp`](https://oom.lt/electronic_ferrite_bead_0603_600_ohm_500_milliamp) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R8 | 2 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4, R5, R6, R7 | 4 | [`electronic_resistor_0603_20000_ohm`](https://oom.lt/electronic_resistor_0603_20000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R9, R10, R11, R12 | 4 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C7 | 47uF | EIA3528 | Component family was inferred, but package size was not. |
| C8 | 47uF | EIA3528 | Component family was inferred, but package size was not. |
| L1 | 270nH | 0603 | The exact normalized component is not present in the OOMP parts directory. |
| U1 | SI4703 | SI470X | No supported OOMP component family could be inferred. |
| U3 | TPA6111 | SO08-TIGHT | No supported OOMP component family could be inferred. |
| U4 | AUDIO-JACKSMD2 | AUDIO-JACK-3.5MM-SMD | No supported OOMP component family could be inferred. |
| Y1 | 32.768kHz | CRYSTAL-32KHZ-SMD | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Si4703_FM_Tuner_Evaluation_Board)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7e0f2f) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_si4703_fm_tuner_evaluation_board_spark_fun_si4703_eval_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [radio](../../navigation/board_pattern/radio/README.md) / [fm](../../navigation/board_pattern/radio/fm/README.md) / [example_0004](../board_pattern_radio_fm/example/example_0004/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Si4703 Eval modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0461/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Crystal network](#circuit-1) | [Pullups · I²C](#circuit-2) | [Amplifier](#circuit-3) | [Capacitor](#circuit-4) | [Rail bias](#circuit-5) | [Resistor](#circuit-6) | [Radio](#circuit-7) | [Radio](#circuit-8) | [Audio](#circuit-9) | [GPIO header](#circuit-10) | [3.3V rail bypass](#circuit-11)

<a name="circuit-1"></a>
### Crystal network · Y1 · 32.768kHz

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Crystal network · Y1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7e0f2f&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal_network](../../navigation/functional_block/clock/crystal_network/README.md) / [example_0021](../functional_block_clock_crystal_network/example/example_0021/README.md) | Y1 32.768kHz (unmatched) · [C3 22pF](https://oom.lt/electronic_capacitor_0603_22_pico_farad) · [C4 22pF](https://oom.lt/electronic_capacitor_0603_22_pico_farad) |

<a name="circuit-2"></a>
### Pullups · I²C · R3 · 4.7k

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Pullups · I²C · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7e0f2f&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0227](../functional_block_communication_i2c_pullups/example/example_0227/README.md) | [R3 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R8 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |

<a name="circuit-3"></a>
### Amplifier · U3 · TPA6111

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Amplifier · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7e0f2f&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [amplifier](../../navigation/functional_block/audio/amplifier/README.md) / [example_0047](../functional_block_audio_amplifier/example/example_0047/README.md)<br>↳ Local bypass · C6 0.1uF · 3.3V to GND (inferred, 2.77 mm) | U3 TPA6111 (unmatched) · [R4 20k](https://oom.lt/electronic_resistor_0603_20000_ohm) · [R5 20k](https://oom.lt/electronic_resistor_0603_20000_ohm) · [R6 20k](https://oom.lt/electronic_resistor_0603_20000_ohm) · [R7 20k](https://oom.lt/electronic_resistor_0603_20000_ohm) · C7 47uF (unmatched) · C8 47uF (unmatched) · [C9 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C10 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C11 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [L2 Ferrite 2.5k](https://oom.lt/electronic_ferrite_bead_0603_600_ohm_500_milliamp) · [L3 Ferrite 2.5k](https://oom.lt/electronic_ferrite_bead_0603_600_ohm_500_milliamp) |
| [B16 · Local bypass for U3 (inferred) · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7e0f2f&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1174](../functional_block_power_supply_bypass/example/example_1174/README.md) | [C6 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-4"></a>
### Capacitor · C5 · 1nF

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Capacitor · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7e0f2f&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1253](../functional_block_analog_capacitor/example/example_1253/README.md) | [C5 1nF](https://oom.lt/electronic_capacitor_0603_1_nano_farad) |

<a name="circuit-5"></a>
### Rail bias · 2 × 10k

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Rail bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7e0f2f&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1474](../functional_block_analog_rail_bias/example/example_1474/README.md) | [R1 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B6 · Rail bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7e0f2f&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1475](../functional_block_analog_rail_bias/example/example_1475/README.md) | [R2 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-6"></a>
### Resistor · 4 × 330

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Resistor · R10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7e0f2f&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0884](../functional_block_analog_resistor/example/example_0884/README.md) | [R10 330](https://oom.lt/electronic_resistor_0603_330_ohm) |
| [B8 · Resistor · R11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7e0f2f&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0886](../functional_block_analog_resistor/example/example_0886/README.md) | [R11 330](https://oom.lt/electronic_resistor_0603_330_ohm) |
| [B9 · Resistor · R12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7e0f2f&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0887](../functional_block_analog_resistor/example/example_0887/README.md) | [R12 330](https://oom.lt/electronic_resistor_0603_330_ohm) |
| [B10 · Resistor · R9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7e0f2f&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0885](../functional_block_analog_resistor/example/example_0885/README.md) | [R9 330](https://oom.lt/electronic_resistor_0603_330_ohm) |

<a name="circuit-7"></a>
### Radio · L1 · 270nH

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Radio · L1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7e0f2f&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [inductor](../../navigation/functional_block/communication/radio/inductor/README.md) / [example_0005](../functional_block_communication_radio_inductor/example/example_0005/README.md) | L1 270nH (unmatched) |

<a name="circuit-8"></a>
### Radio · U1 · SI4703

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Radio · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7e0f2f&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [si4703](../../navigation/functional_block/communication/radio/si4703/README.md) / [example_0001](../functional_block_communication_radio_si4703/example/example_0001/README.md) | U1 SI4703 (unmatched) |

<a name="circuit-9"></a>
### Audio · U4 · AUDIO-JACKSMD2

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Audio · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7e0f2f&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [audio](../../navigation/functional_block/connector/audio/README.md) / [example_0041](../functional_block_connector_audio/example/example_0041/README.md) | U4 AUDIO-JACKSMD2 (unmatched) |

<a name="circuit-10"></a>
### GPIO header · JP1 · 8 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B14 · GPIO header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7e0f2f&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2176](../functional_block_connector_header/example/example_2176/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP1 M08](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |

<a name="circuit-11"></a>
### 3.3V rail bypass · 0.1uF · 22nF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B15 · 3.3V rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7e0f2f&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1169](../functional_block_power_supply_bypass/example/example_1169/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B17 · 3.3V rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7e0f2f&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1175](../functional_block_power_supply_bypass/example/example_1175/README.md) | [C2 22nF](https://oom.lt/electronic_capacitor_0603_22_nano_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Y1 supplies the reference between RCLK and GPIO3 or GPO3. FMIP reaches the jack sleeve through C5.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

17 blocks · 92 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Component corrections

The original BOM is preserved. Use these corrections when selecting parts.

- L2 — The design specifies a 2.5k ferrite. The 600 ohm match conflicts.
- L3 — The design specifies a 2.5k ferrite. The 600 ohm match conflicts.
<!-- catalogue-blocks:end -->
