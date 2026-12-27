# Hardware/ADC_Block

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

OOMP matched **10 of 16 eligible references (62.5%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 32 other references. The PCB contains 38 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4 | 4 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_200000_ohm`](https://oom.lt/electronic_resistor_0603_200000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| JP2 | EDISON_CONNECTOR_FULLMOUNTING_HOLES | EDISON_DAUGHTER | No supported OOMP component family could be inferred. |
| JP3 | EDISON_CONNECTOR_FULLHEADER | DF40C-70DP-0.4(51) | Component family was inferred, but package size was not. |
| R7 | 0.27 | 0603-RES | The exact normalized component is not present in the OOMP parts directory. |
| U1 | ADS1015 | MSOP10 | No supported OOMP component family could be inferred. |
| U2 | PCA9306 | PCA9306DC-1_1 | No supported OOMP component family could be inferred. |
| U3 | 3.3V | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Edison_ADC_Block)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=89d6be) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_edison_adc_block_adc_block_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [data_conversion](../../navigation/board_pattern/data_conversion/README.md) / [adc](../../navigation/board_pattern/data_conversion/adc/README.md) / [sparkfun](../../navigation/board_pattern/data_conversion/adc/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="ADC Block modules">](oomp_normalized/presentation/module_square.svg)

[Data conversion](#data-conversion-blocks) | [Level translation](#level-translation-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Connector](#connector-blocks)

### Data conversion blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · ADS1015 inputs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=89d6be&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [data_conversion](../../navigation/functional_block/data_conversion/README.md) / [adc](../../navigation/functional_block/data_conversion/adc/README.md) / [ads1015](../../navigation/functional_block/data_conversion/adc/ads1015/README.md) / [sparkfun](../../navigation/functional_block/data_conversion/adc/ads1015/sparkfun/README.md) / [spar_89d6be](../../navigation/functional_block/data_conversion/adc/ads1015/sparkfun/spar_89d6be/README.md) | U1 ADS1015 (unmatched) · SJ1 JUMPER-PAD-2-NC_BY_PASTE (unmatched) · SJ2 JUMPER-PAD-2-NOYES_SILK (unmatched) · SJ3 JUMPER-PAD-2-NOYES_SILK (unmatched) · SJ4 JUMPER-PAD-2-NOYES_SILK (unmatched) · [R6 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) |

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · PCA9306 bus bridge](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=89d6be&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [pca9306](../../navigation/functional_block/level_translation/integrated/pca9306/README.md) / [sparkfun](../../navigation/functional_block/level_translation/integrated/pca9306/sparkfun/README.md) / [spar_89d6be](../../navigation/functional_block/level_translation/integrated/pca9306/sparkfun/spar_89d6be/README.md) | U2 PCA9306 (unmatched) · [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R3 200k](https://oom.lt/electronic_resistor_0603_200000_ohm) · R4 DNP (unmatched) · R5 DNP (unmatched) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · SJ5 SDA_SEL (unmatched) · SJ6 SCL_SEL (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Reference supply](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=89d6be&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5205](../../navigation/functional_block/power_supply/linear_regulator/mic5205/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/mic5205/sparkfun/README.md) / [spar_89d6be](../../navigation/functional_block/power_supply/linear_regulator/mic5205/sparkfun/spar_89d6be/README.md) | U3 3.3V (unmatched) · [R7 0.27](https://oom.lt/electronic_resistor_0603_0_27_ohm) (candidate) · [C5 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=89d6be&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_89d6be](../../navigation/functional_block/analog/capacitor/sparkfun/spar_89d6be/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B5 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=89d6be&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_89d6be](../../navigation/functional_block/analog/capacitor/sparkfun/spar_89d6be/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B6 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=89d6be&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_89d6be](../../navigation/functional_block/analog/capacitor/sparkfun/spar_89d6be/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · ADC terminals](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=89d6be&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_89d6be](../../navigation/functional_block/connector/header/sparkfun/spar_89d6be/README.md) | [JP1 M08LOCK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B8 · Edison](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=89d6be&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [edison](../../navigation/functional_block/connector/header/edison/README.md) / [sparkfun](../../navigation/functional_block/connector/header/edison/sparkfun/README.md) / [spar_239f55](../../navigation/functional_block/connector/header/edison/sparkfun/spar_239f55/README.md) | JP3 EDISON_CONNECTOR_FULLHEADER (unmatched) |
| [B9 · Edison](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=89d6be&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [host](../../navigation/functional_block/connector/host/README.md) / [edison](../../navigation/functional_block/connector/host/edison/README.md) / [sparkfun](../../navigation/functional_block/connector/host/edison/sparkfun/README.md) / [spar_239f55](../../navigation/functional_block/connector/host/edison/sparkfun/spar_239f55/README.md) | JP2 EDISON_CONNECTOR_FULLMOUNTING_HOLES (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

ADS1015 uses VSYS. VREF is an exposed MIC5205 output with R7 and C5. SJ5 and SJ6 select bus 1 or 6. R4/R5 marked DNP.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

9 blocks · 201 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B7) | ADC terminals | U1 AIN0-3 form two labelled differential pairs. Each has access to the U3 VREF supply and ground. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B8) | Edison expansion stack | Passes GP lines, I2C1/6, SPI2, UART1/2, I2S2, SD, clocks, USB and supply controls to the next block. GP19/20 and GP27/28 reach SJ5 and SJ6. |
<!-- catalogue-blocks:end -->
