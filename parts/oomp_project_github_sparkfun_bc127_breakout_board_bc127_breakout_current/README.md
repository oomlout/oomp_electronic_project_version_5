# Hardware/BC127_Breakout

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

OOMP matched **23 of 34 eligible references (67.6%)**. Those matches cover 13 distinct catalogue entries. The matcher excluded 28 other references. The PCB contains 38 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2 | 1 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_0603_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_16_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_15_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_15_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP4, JP5 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP6 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q3 | 1 | [`electronic_transistor_sot_23_bipolar_pnp_40_volt_600_milliamp_onsemi_mmbt4403`](https://oom.lt/electronic_transistor_sot_23_bipolar_pnp_40_volt_600_milliamp_onsemi_mmbt4403) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R5, R6, R7, R8, R9, R10, R13 | 8 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R4 | 3 | [`electronic_resistor_0603_240_ohm`](https://oom.lt/electronic_resistor_0603_240_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R12 | 1 | [`electronic_resistor_0805_0_22_ohm`](https://oom.lt/electronic_resistor_0805_0_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| C3 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| D4 | BA340A | SMA-DIODE | Component family was inferred, but package size was not. |
| D5 | BA340A | SMA-DIODE | Component family was inferred, but package size was not. |
| D6 | BA340A | SMA-DIODE | Component family was inferred, but package size was not. |
| JP1 | FTDI_BASICPTH | FTDI_BASIC | No supported OOMP component family could be inferred. |
| Q1 | MOSFET-NCHANNELBSS138 | SOT23 | Component family was inferred, but package size was not. |
| Q2 | MOSFET-NCHANNELBSS138 | SOT23 | Component family was inferred, but package size was not. |
| R11 | 0.75 | 0805 | The exact normalized component is not present in the OOMP parts directory. |
| U1 | BC127 | BC127_XTRA_PASTE | No supported OOMP component family could be inferred. |
| U2 | MIC5219 3.3V | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/BC127_Breakout_Board)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d7be83) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_bc127_breakout_board_bc127_breakout_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [bluetooth](../../navigation/board_pattern/interface/bluetooth/README.md) / [sparkfun](../../navigation/board_pattern/interface/bluetooth/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="BC127 Breakout modules">](oomp_normalized/presentation/module_square.svg)

[Power supply](#power-supply-blocks) | [Level translation](#level-translation-blocks) | [Indicator](#indicator-blocks) | [Analog](#analog-blocks) | [Battery](#battery-blocks) | [Communication](#communication-blocks) | [Connector](#connector-blocks) | [Programming](#programming-blocks)

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Source selection](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d7be83&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [diode_or](../../navigation/functional_block/power_supply/diode_or/README.md) / [sparkfun](../../navigation/functional_block/power_supply/diode_or/sparkfun/README.md) / [spar_d7be83](../../navigation/functional_block/power_supply/diode_or/sparkfun/spar_d7be83/README.md) | D4 BA340A (unmatched) · D5 BA340A (unmatched) · D6 BA340A (unmatched) · [C3 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt) (candidate) |
| [B7 · MIC5219 3.3V](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d7be83&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5219](../../navigation/functional_block/power_supply/linear_regulator/mic5219/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/mic5219/sparkfun/README.md) / [spar_d7be83](../../navigation/functional_block/power_supply/linear_regulator/mic5219/sparkfun/spar_d7be83/README.md) | U2 MIC5219 3.3V (unmatched) · [C1 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt) (candidate) · [C2 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · TX translation](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d7be83&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [uart](../../navigation/functional_block/level_translation/mosfet/uart/README.md) / [sparkfun](../../navigation/functional_block/level_translation/mosfet/uart/sparkfun/README.md) / [spar_d7be83](../../navigation/functional_block/level_translation/mosfet/uart/sparkfun/spar_d7be83/README.md) | Q1 MOSFET-NCHANNELBSS138 (unmatched) · [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R5 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B3 · RTS translation](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d7be83&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [uart](../../navigation/functional_block/level_translation/mosfet/uart/README.md) / [sparkfun](../../navigation/functional_block/level_translation/mosfet/uart/sparkfun/README.md) / [spar_d7be83_b3](../../navigation/functional_block/level_translation/mosfet/uart/sparkfun/spar_d7be83_b3/README.md) | Q2 MOSFET-NCHANNELBSS138 (unmatched) · [R6 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R7 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d7be83&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_d7be83](../../navigation/functional_block/indicator/activity/sparkfun/spar_d7be83/README.md) | [D3 BLUE](https://oom.lt/electronic_led_0603_blue) · [R3 240](https://oom.lt/electronic_resistor_0603_240_ohm) |
| [B5 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d7be83&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_d7be83_b5](../../navigation/functional_block/indicator/activity/sparkfun/spar_d7be83_b5/README.md) | [D1 GREEN](https://oom.lt/electronic_led_0603_green) · [R2 240](https://oom.lt/electronic_resistor_0603_240_ohm) |
| [B6 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d7be83&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_d7be83_b6](../../navigation/functional_block/indicator/activity/sparkfun/spar_d7be83_b6/README.md) | [D2 RED](https://oom.lt/electronic_led_0603_red) · [R4 240](https://oom.lt/electronic_resistor_0603_240_ohm) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d7be83&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_d7be83](../../navigation/functional_block/analog/capacitor/sparkfun/spar_d7be83/README.md) | [C4 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |
| [B9 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d7be83&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_d7be83](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_d7be83/README.md) | [R11 0.75](https://oom.lt/electronic_resistor_0805_0_75_ohm) (candidate) |
| [B10 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d7be83&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_d7be83_b10](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_d7be83_b10/README.md) | [R13 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B11 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d7be83&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_d7be83](../../navigation/functional_block/analog/resistor/sparkfun/spar_d7be83/README.md) | [R12 0.22](https://oom.lt/electronic_resistor_0805_0_22_ohm) |
| [B12 · Series resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d7be83&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [series_resistor](../../navigation/functional_block/analog/series_resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/series_resistor/sparkfun/README.md) / [spar_d7be83](../../navigation/functional_block/analog/series_resistor/sparkfun/spar_d7be83/README.md) | [R8 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B13 · Series resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d7be83&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [series_resistor](../../navigation/functional_block/analog/series_resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/series_resistor/sparkfun/README.md) / [spar_d7be83_b13](../../navigation/functional_block/analog/series_resistor/sparkfun/spar_d7be83_b13/README.md) | [R9 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Battery blocks

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Charger](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d7be83&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [sparkfun](../../navigation/functional_block/battery/charger/sparkfun/README.md) / [spar_d7be83](../../navigation/functional_block/battery/charger/sparkfun/spar_d7be83/README.md) | [Q3 MMBT4403](https://oom.lt/electronic_transistor_sot_23_bipolar_pnp_40_volt_600_milliamp_onsemi_mmbt4403) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Bc127](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d7be83&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [bluetooth](../../navigation/functional_block/communication/radio/bluetooth/README.md) / [bc127](../../navigation/functional_block/communication/radio/bluetooth/bc127/README.md) / [sparkfun](../../navigation/functional_block/communication/radio/bluetooth/bc127/sparkfun/README.md) / [spar_d7be83](../../navigation/functional_block/communication/radio/bluetooth/bc127/sparkfun/spar_d7be83/README.md) | U1 BC127 (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Battery](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d7be83&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_d7be83](../../navigation/functional_block/connector/header/sparkfun/spar_d7be83/README.md) | [JP6 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B17 · Speaker pairs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d7be83&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_d7be83_b17](../../navigation/functional_block/connector/header/sparkfun/spar_d7be83_b17/README.md) | [JP4 M06SIP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B18 · Mic pairs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d7be83&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_d7be83_b18](../../navigation/functional_block/connector/header/sparkfun/spar_d7be83_b18/README.md) | [JP5 M06SIP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B19 · Digital ports](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d7be83&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_d7be83_b19](../../navigation/functional_block/connector/header/sparkfun/spar_d7be83_b19/README.md) | [JP3 M15](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_15_pin) |
| [B20 · Module I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d7be83&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_d7be83_b20](../../navigation/functional_block/connector/header/sparkfun/spar_d7be83_b20/README.md) | [JP2 M16PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) |
| [B21 · Uart](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d7be83&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [uart](../../navigation/functional_block/connector/header/uart/README.md) / [sparkfun](../../navigation/functional_block/connector/header/uart/sparkfun/README.md) / [spar_d7be83](../../navigation/functional_block/connector/header/uart/sparkfun/spar_d7be83/README.md) | JP1 FTDI_BASICPTH (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d7be83&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [sparkfun](../../navigation/functional_block/programming/reset_bias/sparkfun/README.md) / [spar_d7be83](../../navigation/functional_block/programming/reset_bias/sparkfun/spar_d7be83/README.md) | [R10 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

R5 and R7 go to VIN despite the converted 5V split. D4 to D6 combine battery, FTDI and USB sources. R11 links VBAT_SENSE to battery. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

22 blocks · 162 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP6](oomp_normalized/presentation/functional_blocks.html#B16) | Battery | V_BAT feeds D4 and the R11 sense path. GND returns to U1. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B17) | Speaker pairs | Both SPKR pairs run directly to U1 with 3.3V and ground. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B18) | Mic pairs | Both MIC pairs, MIC_BIAS_A and ground reach U1. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B19) | Digital ports | RX/TX, CTS/RTS and USB_P/N reach U1. SPI and PCM share four pins under SPI/PCM control. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B20) | Module I/O | AIO_1, CAP_SENSE_1 to 4, LED outputs and PIO_0 to 7 reach U1. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B21) | FTDI serial | TX and RTS use Q1 and Q2. RX and CTS go through R8 and R9. V_FTDI feeds D5. |
<!-- catalogue-blocks:end -->
