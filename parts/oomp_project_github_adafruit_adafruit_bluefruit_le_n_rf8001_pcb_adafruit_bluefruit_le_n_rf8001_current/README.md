# Adafruit Bluefruit LE nRF8001 v2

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

OOMP matched **21 of 32 eligible references (65.6%)**. Those matches cover 14 distinct catalogue entries. The matcher excluded 38 other references. The PCB contains 38 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C13, C14 | 4 | [`electronic_capacitor_0805_15_pico_farad`](https://oom.lt/electronic_capacitor_0805_15_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0402_2_2_nano_farad`](https://oom.lt/electronic_capacitor_0402_2_2_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C10, C12 | 3 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5 | 1 | [`electronic_capacitor_0402_1_8_pico_farad`](https://oom.lt/electronic_capacitor_0402_1_8_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6 | 1 | [`electronic_capacitor_0402_1_2_pico_farad`](https://oom.lt/electronic_capacitor_0402_1_2_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C7 | 1 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C8 | 1 | [`electronic_capacitor_0603_1_nano_farad`](https://oom.lt/electronic_capacitor_0603_1_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C9, C16, C17 | 3 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C11 | 1 | [`electronic_capacitor_0805_33_nano_farad`](https://oom.lt/electronic_capacitor_0805_33_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C15 | 1 | [`electronic_capacitor_0402_1_5_pico_farad`](https://oom.lt/electronic_capacitor_0402_1_5_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| L4 | 1 | [`electronic_inductor_0603_10_micro_henry`](https://oom.lt/electronic_inductor_0603_10_micro_henry) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0805_22000_ohm`](https://oom.lt/electronic_resistor_0805_22000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| FB1 | MMZ1608B121C | 0805 | The component value could not be normalized into an OOMP ID. |
| L1 | 8.2nH | _0402 | The exact normalized component is not present in the OOMP parts directory. |
| L2 | 5.6nH | _0402 | The exact normalized component is not present in the OOMP parts directory. |
| L3 | 3.9nH | _0402 | The exact normalized component is not present in the OOMP parts directory. |
| L5 | 15nH | _0603 | The exact normalized component is not present in the OOMP parts directory. |
| U1 | nRF8001 | QFN32_5MM | No supported OOMP component family could be inferred. |
| U2 | MIC5225-3.3v | SOT23-5 | No supported OOMP component family could be inferred. |
| U3 | 74HC4050D | TSSOP16 | No supported OOMP component family could be inferred. |
| U$28 | ANTENNA_PCBNRF8001_1.6MM | ANT_PCB_2.4GHZ_NRF8001_1.6MM_1OZ | No supported OOMP component family could be inferred. |
| Y1 | 16MHz | CRYSTAL_3.2X2.5 | Component family was inferred, but package size was not. |
| Y2 | FC-255 32.7680K-A3 | CRYSTAL_8X3.8 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Bluefruit-LE-nRF8001-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1d1e1d) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_bluefruit_le_n_rf8001_pcb_adafruit_bluefruit_le_n_rf8001_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [radio](../../navigation/board_pattern/radio/README.md) / [spi](../../navigation/board_pattern/radio/spi/README.md) / [adafruit](../../navigation/board_pattern/radio/spi/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Bluefruit LE n RF8001 modules">](oomp_normalized/presentation/module_square.svg)

[Clock](#clock-blocks) | [Communication](#communication-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Connector](#connector-blocks) | [Level translation](#level-translation-blocks)

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Crystal and loads](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1d1e1d&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0012](../functional_block_clock_crystal/example/example_0012/README.md) | Y1 16MHz (unmatched) · [C1 15pF](https://oom.lt/electronic_capacitor_0805_15_pico_farad) · [C2 15pF](https://oom.lt/electronic_capacitor_0805_15_pico_farad) |
| [B2 · Crystal and loads](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1d1e1d&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0013](../functional_block_clock_crystal/example/example_0013/README.md) | Y2 FC-255 32.7680K-A3 (unmatched) · [C13 15pF](https://oom.lt/electronic_capacitor_0805_15_pico_farad) · [C14 15pF](https://oom.lt/electronic_capacitor_0805_15_pico_farad) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Antenna matching](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1d1e1d&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [matching](../../navigation/functional_block/communication/radio/matching/README.md) / [example_0001](../functional_block_communication_radio_matching/example/example_0001/README.md) | [L1 8.2nH](https://oom.lt/electronic_inductor_0402_8_2_nano_henry) (candidate) · [L2 5.6nH](https://oom.lt/electronic_inductor_0402_5_6_nano_henry) (candidate) · [L3 3.9nH](https://oom.lt/electronic_inductor_0402_3_9_nano_henry) (candidate) · [C5 1.8pF](https://oom.lt/electronic_capacitor_0402_1_8_pico_farad) · [C6 1.2pF](https://oom.lt/electronic_capacitor_0402_1_2_pico_farad) · [C15 1.5pF](https://oom.lt/electronic_capacitor_0402_1_5_pico_farad) |
| [B10 · Nrf8001](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1d1e1d&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [nrf8001](../../navigation/functional_block/communication/radio/nrf8001/README.md) / [example_0001](../functional_block_communication_radio_nrf8001/example/example_0001/README.md) | U1 nRF8001 (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · MIC5225-3.3v](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1d1e1d&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5225](../../navigation/functional_block/power_supply/linear_regulator/mic5225/README.md) / [example_0006](../functional_block_power_supply_linear_regulator_mic5225/example/example_0006/README.md) | U2 MIC5225-3.3v (unmatched) · [C16 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B14 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1d1e1d&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0114](../functional_block_power_supply_bypass/example/example_0114/README.md) | [C12 0.1µF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B15 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1d1e1d&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0115](../functional_block_power_supply_bypass/example/example_0115/README.md) | [C4 0.1µF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B16 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1d1e1d&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0116](../functional_block_power_supply_bypass/example/example_0116/README.md) | [C17 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B17 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1d1e1d&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0116](../functional_block_power_supply_bypass/example/example_0116/README.md) | [C9 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B18 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1d1e1d&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0117](../functional_block_power_supply_bypass/example/example_0117/README.md) | [C8 1nF](https://oom.lt/electronic_capacitor_0603_1_nano_farad) |
| [B19 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1d1e1d&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0118](../functional_block_power_supply_bypass/example/example_0118/README.md) | [C7 1µF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |
| [B20 · Ferrite](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1d1e1d&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [ferrite](../../navigation/functional_block/power_supply/ferrite/README.md) / [example_0009](../functional_block_power_supply_ferrite/example/example_0009/README.md) | FB1 MMZ1608B121C (unmatched) |
| [B21 · Inductor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1d1e1d&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [inductor](../../navigation/functional_block/power_supply/inductor/README.md) / [example_0005](../functional_block_power_supply_inductor/example/example_0005/README.md) | [L4 10µH](https://oom.lt/electronic_inductor_0603_10_micro_henry) |
| [B22 · Inductor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1d1e1d&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [inductor](../../navigation/functional_block/power_supply/inductor/README.md) / [example_0006](../functional_block_power_supply_inductor/example/example_0006/README.md) | [L5 15nH](https://oom.lt/electronic_inductor_0603_15_nano_henry) (candidate) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1d1e1d&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0059](../functional_block_analog_capacitor/example/example_0059/README.md) | [C10 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B6 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1d1e1d&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0060](../functional_block_analog_capacitor/example/example_0060/README.md) | [C3 2.2nF](https://oom.lt/electronic_capacitor_0402_2_2_nano_farad) |
| [B7 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1d1e1d&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0061](../functional_block_analog_capacitor/example/example_0061/README.md) | [C11 33nF](https://oom.lt/electronic_capacitor_0805_33_nano_farad) |
| [B8 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1d1e1d&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0082](../functional_block_analog_rail_bias/example/example_0082/README.md) | [R2 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B9 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1d1e1d&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0083](../functional_block_analog_rail_bias/example/example_0083/README.md) | [R1 22K](https://oom.lt/electronic_resistor_0805_22000_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Antenna](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1d1e1d&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [antenna](../../navigation/functional_block/connector/antenna/README.md) / [example_0002](../functional_block_connector_antenna/example/example_0002/README.md) | U$28 ANTENNA_PCBNRF8001_1.6MM (unmatched) |
| [B12 · SPI and control](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1d1e1d&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0158](../functional_block_connector_header/example/example_0158/README.md) | [JP1 HEADER-1X1070MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B13 · 74hc4050](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1d1e1d&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [74hc4050](../../navigation/functional_block/level_translation/integrated/74hc4050/README.md) / [example_0006](../functional_block_level_translation_integrated_74hc4050/example/example_0006/README.md) | U3 74HC4050D (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U3 buffers REQN, RESET, MOSI and SCK. RDYN returns directly. L4 and L5 are in the DCC branch.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

22 blocks · 117 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B12) | SPI and control | SCK, MOSI, RESET and REQN reach U3. MISO, RDYN and ACTIVE reach U1 directly. |
<!-- catalogue-blocks:end -->
