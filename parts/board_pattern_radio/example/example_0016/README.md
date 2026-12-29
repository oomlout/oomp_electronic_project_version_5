<!-- pattern-examples:start -->
# Spark Fun Transceiver Breakout NRF24 LU1 · example_0016

[board_pattern_radio](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_transceiver_breakout_n_rf24_lu1_rp_sma_spark_fun_transceiver_breakout_nrf24_lu1_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=df1f47)

[<img src="../../../oomp_project_github_sparkfun_transceiver_breakout_n_rf24_lu1_rp_sma_spark_fun_transceiver_breakout_nrf24_lu1_current/oomp_normalized/presentation/module_square.svg" width="540" alt="df1f47 modules">](../../../oomp_project_github_sparkfun_transceiver_breakout_n_rf24_lu1_rp_sma_spark_fun_transceiver_breakout_nrf24_lu1_current/README.md#inside-the-board)

Source · sparkfun · df1f47 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_transceiver_breakout_n_rf24_lu1_rp_sma_spark_fun_transceiver_breakout_nrf24_lu1_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · usb

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Crystal network](../../../../navigation/functional_block/clock/crystal_network/README.md) | Q1 · 16MHz | [B1](../../../functional_block_clock_crystal_network/example/example_0026/README.md) |
| [Radio](../../../../navigation/functional_block/communication/radio/matching/README.md) | L1 · 4.7nH | [B2](../../../functional_block_communication_radio_matching/example/example_0010/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/README.md) | U1 · 3.3V<br>Output bypass C1 | [B3](../../../functional_block_power_supply_linear_regulator/example/example_0115/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 33nF | [B4](../../../functional_block_analog_capacitor/example/example_1681/README.md), [B5](../../../functional_block_analog_capacitor/example/example_1682/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 10 · 10k + 1 more | [B6](../../../functional_block_analog_rail_bias/example/example_1968/README.md), [B7](../../../functional_block_analog_rail_bias/example/example_1969/README.md), [B8](../../../functional_block_analog_rail_bias/example/example_1970/README.md) |
| [Radio](../../../../navigation/functional_block/communication/radio/README.md) | U2 · NRF24LU1<br>Local bypass C13 (inferred) | [B9](../../../functional_block_communication_radio/example/example_0024/README.md), [B16](../../../functional_block_power_supply_bypass/example/example_1373/README.md) |
| [USB](../../../../navigation/functional_block/communication/usb/series/README.md) | 2 × 22 | [B10](../../../functional_block_communication_usb_series/example/example_0011/README.md), [B11](../../../functional_block_communication_usb_series/example/example_0012/README.md) |
| [Coaxial](../../../../navigation/functional_block/connector/coaxial/README.md) | J$1 · SMA_EDGE | [B12](../../../functional_block_connector_coaxial/example/example_0023/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | JP1 · 10 pads · 2.54 mm | [B13](../../../functional_block_connector_header/example/example_2799/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | X1 · USBSMD | [B14](../../../functional_block_connector_usb/example/example_0367/README.md) |
| [VCC rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 10n · 0.1uF | [B15](../../../functional_block_power_supply_bypass/example/example_1388/README.md), [B17](../../../functional_block_power_supply_bypass/example/example_1374/README.md), [B18](../../../functional_block_power_supply_bypass/example/example_1375/README.md) |
| [VBUS rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C14 · 10uF | [B19](../../../functional_block_power_supply_bypass/example/example_1376/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R5 · 10k | [B20](../../../functional_block_programming_reset_bias/example/example_0166/README.md) |
<!-- pattern-examples:end -->
