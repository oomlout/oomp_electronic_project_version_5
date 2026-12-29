# Adafruit I2S Amplifier BFF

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

OOMP matched **14 of 15 eligible references (93.3%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 41 other references. The PCB contains 43 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5, C6 | 2 | [`electronic_capacitor_0603_220_pico_farad`](https://oom.lt/electronic_capacitor_0603_220_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| FB1, FB2 | 2 | [`electronic_ferrite_bead_0603_600_ohm_500_milliamp`](https://oom.lt/electronic_ferrite_bead_0603_600_ohm_500_milliamp) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2, JP4, JP5 | 3 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_1000000_ohm`](https://oom.lt/electronic_resistor_0603_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_560000_ohm`](https://oom.lt/electronic_resistor_0603_560000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U1 | 1 | [`electronic_ic_amplifier_class_d_i2s_mono_tqfn_16_maxim_integrated_max98357aete_t`](https://oom.lt/electronic_ic_amplifier_class_d_i2s_mono_tqfn_16_maxim_integrated_max98357aete_t) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U$1 | CON_MOLEX_2P | 53398-0271 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-I2S-Amplifier-BFF-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0ca2cf) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_i2_s_amplifier_bff_pcb_adafruit_i2_s_amplifier_bff_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [audio](../../navigation/board_pattern/audio/README.md) / [amplifier](../../navigation/board_pattern/audio/amplifier/README.md) / [example_0004](../board_pattern_audio_amplifier/example/example_0004/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit I2 S Amplifier BFF modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²S](../interface_audio_i2s/example/example_0002/README.md) · [I²C](../interface_digital_i2c/example/example_0053/README.md) · [SPI](../interface_digital_spi/example/example_0017/README.md) |
| [Component role](../component_role/README.md) | [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0040/README.md) |

[Output filter](#circuit-1) | [Amplifier](#circuit-2) | [Signal link](#circuit-3) | [Audio](#circuit-4) | [Castellated](#circuit-5) | [I²S DIN header](#circuit-6)

<a name="circuit-1"></a>
### Output filter · FB1 · Ferrite

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Output filter · FB1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0ca2cf&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [output_filter](../../navigation/functional_block/audio/output_filter/README.md) / [example_0001](../functional_block_audio_output_filter/example/example_0001/README.md) | [FB1 Ferrite](https://oom.lt/electronic_ferrite_bead_0603_600_ohm_500_milliamp) · [FB2 Ferrite](https://oom.lt/electronic_ferrite_bead_0603_600_ohm_500_milliamp) · [C6 220pF](https://oom.lt/electronic_capacitor_0603_220_pico_farad) · [C5 220pF](https://oom.lt/electronic_capacitor_0603_220_pico_farad) |

<a name="circuit-2"></a>
### Amplifier · U1 · MAX98357A

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Amplifier · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0ca2cf&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [amplifier](../../navigation/functional_block/audio/amplifier/README.md) / [example_0002](../functional_block_audio_amplifier/example/example_0002/README.md)<br>↳ Local bypass · C1 0.1uF · +5V to GND<br>↳ Local bypass · C2 10uF · +5V to GND | [U1 MAX98357A](https://oom.lt/electronic_ic_amplifier_class_d_i2s_mono_tqfn_16_maxim_integrated_max98357aete_t) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [R1 1M](https://oom.lt/electronic_resistor_0603_1000000_ohm) · [R2 560K](https://oom.lt/electronic_resistor_0603_560000_ohm) · SJ4 SOLDERJUMPER_2WAY (unmatched) |

<a name="circuit-3"></a>
### Signal link · 3 × SOLDERJUMPERCLOSED

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Signal link · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0ca2cf&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [signal_link](../../navigation/functional_block/configuration/signal_link/README.md) / [example_0006](../functional_block_configuration_signal_link/example/example_0006/README.md) | SJ1 SOLDERJUMPERCLOSED (unmatched) |
| [B4 · Signal link · SJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0ca2cf&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [signal_link](../../navigation/functional_block/configuration/signal_link/README.md) / [example_0007](../functional_block_configuration_signal_link/example/example_0007/README.md) | SJ2 SOLDERJUMPERCLOSED (unmatched) |
| [B5 · Signal link · SJ3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0ca2cf&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [signal_link](../../navigation/functional_block/configuration/signal_link/README.md) / [example_0008](../functional_block_configuration_signal_link/example/example_0008/README.md) | SJ3 SOLDERJUMPERCLOSED (unmatched) |

<a name="circuit-4"></a>
### Audio · U$1 · CON_MOLEX_2P

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Audio · U$1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0ca2cf&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [audio](../../navigation/functional_block/connector/audio/README.md) / [example_0014](../functional_block_connector_audio/example/example_0014/README.md) | U$1 CON_MOLEX_2P (unmatched) |

<a name="circuit-5"></a>
### Castellated · 2 × HEADER-1X7_CASTEL

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Castellated · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0ca2cf&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [castellated](../../navigation/functional_block/connector/castellated/README.md) / [example_0001](../functional_block_connector_castellated/example/example_0001/README.md) | [JP1 HEADER-1X7_CASTEL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |
| [B8 · Castellated · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0ca2cf&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [castellated](../../navigation/functional_block/connector/castellated/README.md) / [example_0002](../functional_block_connector_castellated/example/example_0002/README.md) | [JP3 HEADER-1X7_CASTEL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |

<a name="circuit-6"></a>
### I²S DIN header · 3 × 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B9 · I²S DIN header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0ca2cf&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0061](../functional_block_connector_header/example/example_0061/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) | [JP2 HEADER-1X12MM](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B10 · I²S LRCLK header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0ca2cf&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0062](../functional_block_connector_header/example/example_0062/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) | [JP4 HEADER-1X12MM](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B11 · I²S BCLK header · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0ca2cf&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0063](../functional_block_connector_header/example/example_0063/README.md)<br>JP5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) | [JP5 HEADER-1X12MM](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

SJ1–3 have WIRE lands from A2/A1/A0 to BCLK/LRCLK/DIN. SJ4 selects SD_MODE. GAIN has no peer. Amplifier uses +5V. Link states and ferrite ratings unknown.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

11 blocks · 73 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B9) | I²S DIN | DIN reaches U1 directly and has a link via SJ3 to A0. Cut state unknown. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B10) | I²S LRCLK | LRCLK reaches U1 directly and has a link via SJ2 to A1. Cut state unknown. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B11) | I²S BCLK | BCLK reaches U1 directly and has a link via SJ1 to A2. Cut state unknown. |
<!-- catalogue-blocks:end -->
