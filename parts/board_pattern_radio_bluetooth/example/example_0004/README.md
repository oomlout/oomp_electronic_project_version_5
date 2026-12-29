<!-- pattern-examples:start -->
# Adafruit Bluefruit LE n RF8001 · example_0004

[board_pattern_radio_bluetooth](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_bluefruit_le_n_rf8001_pcb_adafruit_bluefruit_le_n_rf8001_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1d1e1d)

[<img src="../../../oomp_project_github_adafruit_adafruit_bluefruit_le_n_rf8001_pcb_adafruit_bluefruit_le_n_rf8001_current/oomp_normalized/presentation/module_square.svg" width="540" alt="1d1e1d modules">](../../../oomp_project_github_adafruit_adafruit_bluefruit_le_n_rf8001_pcb_adafruit_bluefruit_le_n_rf8001_current/README.md#inside-the-board)

Source · adafruit · 1d1e1d · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_bluefruit_le_n_rf8001_pcb_adafruit_bluefruit_le_n_rf8001_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · spi

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | 16MHz · FC-255 32.7680K-A3 | [B1](../../../functional_block_clock_crystal/example/example_0012/README.md), [B2](../../../functional_block_clock_crystal/example/example_0013/README.md) |
| [Radio](../../../../navigation/functional_block/communication/radio/matching/README.md) | L1 · 8.2nH | [B3](../../../functional_block_communication_radio_matching/example/example_0001/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/mic5225/README.md) | U2 · MIC5225-3.3v<br>Input bypass C16 | [B4](../../../functional_block_power_supply_linear_regulator_mic5225/example/example_0006/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 0.1uF · 2.2nF + 1 more | [B5](../../../functional_block_analog_capacitor/example/example_0059/README.md), [B6](../../../functional_block_analog_capacitor/example/example_0060/README.md), [B7](../../../functional_block_analog_capacitor/example/example_0061/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 10K · 22K | [B8](../../../functional_block_analog_rail_bias/example/example_0082/README.md), [B9](../../../functional_block_analog_rail_bias/example/example_0083/README.md) |
| [Radio](../../../../navigation/functional_block/communication/radio/nrf8001/README.md) | U1 · nRF8001<br>Local bypass C8 (inferred) | [B10](../../../functional_block_communication_radio_nrf8001/example/example_0001/README.md), [B18](../../../functional_block_power_supply_bypass/example/example_0117/README.md) |
| [Antenna](../../../../navigation/functional_block/connector/antenna/README.md) | U$28 · ANTENNA_PCBNRF8001_1.6MM | [B11](../../../functional_block_connector_antenna/example/example_0002/README.md) |
| [SPI header](../../../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | JP1 · 10 pads · 2.54 mm | [B12](../../../functional_block_connector_header/example/example_0158/README.md) |
| [74hc4050](../../../../navigation/functional_block/level_translation/integrated/74hc4050/README.md) | U3 · 74HC4050D | [B13](../../../functional_block_level_translation_integrated_74hc4050/example/example_0006/README.md) |
| [VDD rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 10µF · 0.1µF | [B14](../../../functional_block_power_supply_bypass/example/example_0114/README.md), [B16](../../../functional_block_power_supply_bypass/example/example_0116/README.md), [B17](../../../functional_block_power_supply_bypass/example/example_0116/README.md) |
| [AVDD rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 0.1µF · 1µF | [B15](../../../functional_block_power_supply_bypass/example/example_0115/README.md), [B19](../../../functional_block_power_supply_bypass/example/example_0118/README.md) |
| [Ferrite](../../../../navigation/functional_block/power_supply/ferrite/README.md) | FB1 · MMZ1608B121C | [B20](../../../functional_block_power_supply_ferrite/example/example_0009/README.md) |
| [Inductor](../../../../navigation/functional_block/power_supply/inductor/README.md) | 10µH · 15nH | [B21](../../../functional_block_power_supply_inductor/example/example_0005/README.md), [B22](../../../functional_block_power_supply_inductor/example/example_0006/README.md) |
<!-- pattern-examples:end -->
