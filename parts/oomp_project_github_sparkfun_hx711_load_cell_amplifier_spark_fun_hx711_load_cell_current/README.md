# hardware/SparkFun_HX711_Load_Cell

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_hx711_load_cell_amplifier_spark_fun_hx711_load_cell_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **19 of 22 eligible references (86.4%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 27 other references. The PCB contains 30 footprints. The last render placed 13 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C5 | 5 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J1, JP4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| Q1 | 1 | [`electronic_transistor_sot_23_bipolar_pnp_40_volt_600_milliamp_onsemi_mmbt4403`](https://oom.lt/electronic_transistor_sot_23_bipolar_pnp_40_volt_600_milliamp_onsemi_mmbt4403) | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| R1 | 1 | [`electronic_resistor_0603_20000_ohm`](https://oom.lt/electronic_resistor_0603_20000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2 | 1 | [`electronic_resistor_0603_8200_ohm`](https://oom.lt/electronic_resistor_0603_8200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R4 | 2 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| STANDOFF1, STANDOFF2, STANDOFF3, STANDOFF4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| U1 | 1 | [`electronic_ic_converter_load_cell_amplifier_sop_16_avia_semiconductor_hx711`](https://oom.lt/electronic_ic_converter_load_cell_amplifier_sop_16_avia_semiconductor_hx711) | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C6 | 10uF | 1210 | The exact normalized component is not present in the OOMP parts directory. |
| C7 | 10uF | 1210 | The exact normalized component is not present in the OOMP parts directory. |
| L1 | 3.3uH | 0805 | The exact normalized component is not present in the OOMP parts directory. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/HX711-Load-Cell-Amplifier)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5959c7) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_hx711_load_cell_amplifier_spark_fun_hx711_load_cell_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor_breakout](../../navigation/board_pattern/sensor_breakout/README.md) / [sparkfun](../../navigation/board_pattern/sensor_breakout/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Spark Fun HX711 Load Cell modules">](oomp_normalized/presentation/module_square.svg)

[Analog](#analog-blocks) | [Power supply](#power-supply-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks)

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Load cell ADC](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5959c7&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [converter](../../navigation/functional_block/analog/converter/README.md) / [hx711](../../navigation/functional_block/analog/converter/hx711/README.md) / [sparkfun](../../navigation/functional_block/analog/converter/hx711/sparkfun/README.md) / [spar_5959c7](../../navigation/functional_block/analog/converter/hx711/sparkfun/spar_5959c7/README.md) | [U1 HX711](https://oom.lt/electronic_ic_converter_load_cell_amplifier_sop_16_avia_semiconductor_hx711) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C6 10uF](https://oom.lt/electronic_capacitor_1210_10_micro_farad) (candidate) |
| [B2 · Channel A filter](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5959c7&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rc_filter](../../navigation/functional_block/analog/rc_filter/README.md) / [differential](../../navigation/functional_block/analog/rc_filter/differential/README.md) / [sparkfun](../../navigation/functional_block/analog/rc_filter/differential/sparkfun/README.md) / [spar_5959c7](../../navigation/functional_block/analog/rc_filter/differential/sparkfun/spar_5959c7/README.md) | [R4 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R3 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Bridge excitation](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5959c7&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/sparkfun/README.md) / [spar_5959c7](../../navigation/functional_block/power_supply/linear_regulator/sparkfun/spar_5959c7/README.md) | [Q1 MMBT4403](https://oom.lt/electronic_transistor_sot_23_bipolar_pnp_40_volt_600_milliamp_onsemi_mmbt4403) · [R1 20k](https://oom.lt/electronic_resistor_0603_20000_ohm) · [R2 8.2K](https://oom.lt/electronic_resistor_0603_8200_ohm) · [L1 3.3uH](https://oom.lt/electronic_inductor_0805_3_3_micro_henry) (candidate) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C7 10uF](https://oom.lt/electronic_capacitor_1210_10_micro_farad) (candidate) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Sample rate](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5959c7&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [mode](../../navigation/functional_block/configuration/mode/README.md) / [sparkfun](../../navigation/functional_block/configuration/mode/sparkfun/README.md) / [spar_5959c7](../../navigation/functional_block/configuration/mode/sparkfun/spar_5959c7/README.md) | SJ2 JUMPER-PAD-2-NC_BY_TRACE (unmatched) · [R5 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Bridge channel B](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5959c7&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_5959c7](../../navigation/functional_block/connector/header/sparkfun/spar_5959c7/README.md) | [JP2 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B6 · HX711 data and clock](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5959c7&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_5959c7_b6](../../navigation/functional_block/connector/header/sparkfun/spar_5959c7_b6/README.md) | [J1 M05PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |
| [B7 · Bridge A and excitation](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5959c7&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_5959c7_b7](../../navigation/functional_block/connector/header/sparkfun/spar_5959c7_b7/README.md) | [JP4 M05PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

HX711 SCK is PD_SCK. Q1 collector reaches AVDD pin and feedback divider before L1. The labelled AVDD excitation is after L1. SJ2 has a 0.254 mm RATE to GND stroke. Cut unknown.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

7 blocks · 59 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B5) | Bridge channel B | B+ and B- reach INB+ and INB- directly without the A channel RC filter. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B6) | HX711 data and clock | DAT and SCK connect to DOUT and PD_SCK. VDD and VCC feed separate digital and analog supply pins. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B7) | Bridge A and excitation | A+ and A- reach INA± via R4/R3. Pin 5 supplies AVDD after L1. Pins 1 and 4 are ground. |
<!-- catalogue-blocks:end -->
