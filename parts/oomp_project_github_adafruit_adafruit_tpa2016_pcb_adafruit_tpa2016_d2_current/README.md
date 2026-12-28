# Adafruit TPA2016D2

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

OOMP matched **15 of 20 eligible references (75.0%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 20 other references. The PCB contains 25 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C9 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3, C4 | 3 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5, C6, C7, C8 | 4 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0805_100000_ohm`](https://oom.lt/electronic_resistor_0805_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$20, U$21 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| FB1 | ferrite | _0805MP | The component value could not be normalized into an OOMP ID. |
| FB2 | ferrite | _0805MP | The component value could not be normalized into an OOMP ID. |
| IC1 | TPA2016D2QFN | QFN20_4MM | No supported OOMP component family could be inferred. |
| J1 | TERMBLOCK_1X2 | TERMBLOCK_1X2-3.5MM | No supported OOMP component family could be inferred. |
| J2 | TERMBLOCK_1X2 | TERMBLOCK_1X2-3.5MM | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-TPA2016-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=df1d59) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_tpa2016_pcb_adafruit_tpa2016_d2_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [audio](../../navigation/board_pattern/audio/README.md) / [amplifier](../../navigation/board_pattern/audio/amplifier/README.md) / [example_0003](../board_pattern_audio_amplifier/example/example_0003/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit TPA2016 D2 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0887/README.md) |
| [Component role](../component_role/README.md) | [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0800/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Amplifier](#circuit-1) | [Capacitor](#circuit-2) | [Rail bias](#circuit-3) | [Resistor](#circuit-4) | [I²C header](#circuit-5) | [Terminal](#circuit-6) | [VDD rail bypass](#circuit-7) | [Ferrite](#circuit-8)

<a name="circuit-1"></a>
### Amplifier · IC1 · TPA2016D2QFN

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Amplifier · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=df1d59&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [amplifier](../../navigation/functional_block/audio/amplifier/README.md) / [tpa2016d2](../../navigation/functional_block/audio/amplifier/tpa2016d2/README.md) / [example_0001](../functional_block_audio_amplifier_tpa2016d2/example/example_0001/README.md)<br>↳ Local bypass · C2 0.1µF · AVDD to AGND (inferred, 1.87 mm) | IC1 TPA2016D2QFN (unmatched) · [C5 1µF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C6 1µF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C7 1µF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C8 1µF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |
| [B9 · Local bypass for IC1 (inferred) · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=df1d59&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0724](../functional_block_power_supply_bypass/example/example_0724/README.md) | [C2 0.1µF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |

<a name="circuit-2"></a>
### Capacitor · C3 · 0.1µF

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Capacitor · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=df1d59&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0502](../functional_block_analog_capacitor/example/example_0502/README.md) | [C3 0.1µF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |

<a name="circuit-3"></a>
### Rail bias · R3 · 100K

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Rail bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=df1d59&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0618](../functional_block_analog_rail_bias/example/example_0618/README.md) | [R3 100K](https://oom.lt/electronic_resistor_0805_100000_ohm) |

<a name="circuit-4"></a>
### Resistor · 2 × 10K

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Resistor · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=df1d59&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0308](../functional_block_analog_resistor/example/example_0308/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B5 · Resistor · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=df1d59&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0309](../functional_block_analog_resistor/example/example_0309/README.md) | [R2 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

<a name="circuit-5"></a>
### I²C header · JP1 · 10 pads · 2.54 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · I²C header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=df1d59&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1118](../functional_block_connector_header/example/example_1118/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [JP1 HEADER-1X1070MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |

<a name="circuit-6"></a>
### Terminal · 2 × TERMBLOCK_1X2

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Terminal · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=df1d59&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0140](../functional_block_connector_terminal/example/example_0140/README.md) | J1 TERMBLOCK_1X2 (unmatched) |
| [B8 · Terminal · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=df1d59&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0141](../functional_block_connector_terminal/example/example_0141/README.md) | J2 TERMBLOCK_1X2 (unmatched) |

<a name="circuit-7"></a>
### VDD rail bypass · 2 × 10µF · 0.1µF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B10 · VDD rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=df1d59&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0114](../functional_block_power_supply_bypass/example/example_0114/README.md) | [C4 0.1µF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B11 · VDD rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=df1d59&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0116](../functional_block_power_supply_bypass/example/example_0116/README.md) | [C1 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B12 · VDD rail bypass · C9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=df1d59&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0116](../functional_block_power_supply_bypass/example/example_0116/README.md) | [C9 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-8"></a>
### Ferrite · 2 × ferrite

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Ferrite · FB1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=df1d59&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [ferrite](../../navigation/functional_block/power_supply/ferrite/README.md) / [example_0110](../functional_block_power_supply_ferrite/example/example_0110/README.md) | FB1 ferrite (unmatched) |
| [B14 · Ferrite · FB2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=df1d59&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [ferrite](../../navigation/functional_block/power_supply/ferrite/README.md) / [example_0111](../functional_block_power_supply_ferrite/example/example_0111/README.md) | FB2 ferrite (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

I2C_VCC supplies the bus pull-ups. FB1 and FB2 separate AVDD and AGND. Each speaker uses a differential output pair.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

14 blocks · 63 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B6) | Audio and I²C | Both differential pairs feed IC1 through C5–8. SCL/SDA and SHUTDOWN reach IC1 directly. |
<!-- catalogue-blocks:end -->
