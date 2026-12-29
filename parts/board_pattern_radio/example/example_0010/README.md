<!-- pattern-examples:start -->
# Spark Fun Transceiver Breakout RPSMA · example_0010

[board_pattern_radio](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_transceiver_breakout_n_rf24_l01_rp_sma_spark_fun_transceiver_breakout_rpsma_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=81b635)

[<img src="../../../oomp_project_github_sparkfun_transceiver_breakout_n_rf24_l01_rp_sma_spark_fun_transceiver_breakout_rpsma_current/oomp_normalized/presentation/module_square.svg" width="540" alt="81b635 modules">](../../../oomp_project_github_sparkfun_transceiver_breakout_n_rf24_l01_rp_sma_spark_fun_transceiver_breakout_rpsma_current/README.md#inside-the-board)

Source · sparkfun · 81b635 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_transceiver_breakout_n_rf24_l01_rp_sma_spark_fun_transceiver_breakout_rpsma_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · spi

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Crystal network](../../../../navigation/functional_block/clock/crystal_network/README.md) | Q1 · 16MHz | [B1](../../../functional_block_clock_crystal_network/example/example_0022/README.md) |
| [Radio](../../../../navigation/functional_block/communication/radio/matching/README.md) | L1 · 3.9nH | [B2](../../../functional_block_communication_radio_matching/example/example_0008/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/README.md) | U2 · V_REG_LDOSMD<br>Output bypass C8 · Output bypass C9 | [B3](../../../functional_block_power_supply_linear_regulator/example/example_0086/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | C3 · 33nF | [B4](../../../functional_block_analog_capacitor/example/example_1269/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R2 · 22K | [B5](../../../functional_block_analog_rail_bias/example/example_1493/README.md) |
| [Radio](../../../../navigation/functional_block/communication/radio/README.md) | U1 · NRF24L01SMD | [B6](../../../functional_block_communication_radio/example/example_0016/README.md) |
| [Coaxial](../../../../navigation/functional_block/connector/coaxial/README.md) | J$1 · SMA_EDGE | [B7](../../../functional_block_connector_coaxial/example/example_0010/README.md) |
| [SPI header](../../../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | JP1 · 8 pads · 2.54 mm | [B8](../../../functional_block_connector_header/example/example_2199/README.md) |
| [VCC rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C10 · 10uF | [B9](../../../functional_block_power_supply_bypass/example/example_1123/README.md) |
<!-- pattern-examples:end -->
