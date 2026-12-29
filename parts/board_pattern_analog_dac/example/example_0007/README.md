<!-- pattern-examples:start -->
# Adafruit GP8403 Breakout Board · example_0007

[board_pattern_analog_dac](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_gp8403_breakout_board_pcb_adafruit_gp8403_breakout_board_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7f8f78)

[<img src="../../../oomp_project_github_adafruit_adafruit_gp8403_breakout_board_pcb_adafruit_gp8403_breakout_board_current/oomp_normalized/presentation/module_square.svg" width="540" alt="7f8f78 modules">](../../../oomp_project_github_adafruit_adafruit_gp8403_breakout_board_pcb_adafruit_gp8403_breakout_board_current/README.md#inside-the-board)

Source · adafruit · 7f8f78 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_gp8403_breakout_board_pcb_adafruit_gp8403_breakout_board_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Converter](../../../../navigation/functional_block/analog/converter/gp8403/README.md) | U1 · GP8403 | [B1](../../../functional_block_analog_converter_gp8403/example/example_0001/README.md) |
| [Switching converter](../../../../navigation/functional_block/power_supply/switching_converter/boost/tps61040/README.md) | U3 · TPS61040<br>Input bypass C1 · Input bypass C2 | [B2](../../../functional_block_power_supply_switching_converter_boost_tps61040/example/example_0001/README.md) |
| [Feedback](../../../../navigation/functional_block/power_supply/feedback/divider/feedforward/README.md) | R6 · 87.6k | [B3](../../../functional_block_power_supply_feedback_divider_feedforward/example/example_0002/README.md) |
| [Address bias](../../../../navigation/functional_block/configuration/address_bias/README.md) | 3 × 10K | [B4](../../../functional_block_configuration_address_bias/example/example_0014/README.md), [B5](../../../functional_block_configuration_address_bias/example/example_0015/README.md), [B6](../../../functional_block_configuration_address_bias/example/example_0016/README.md) |
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN3 · 4 pads · 1 mm | [B7](../../../functional_block_connector_i2c_stemma_qt/example/example_0097/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · GREEN | [B8](../../../functional_block_indicator_status_power/example/example_0107/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R1 · 10K | [B9](../../../functional_block_communication_i2c_pullups/example/example_0044/README.md) |
| [Terminal](../../../../navigation/functional_block/connector/terminal/README.md) | JP2 · 1x4 2.54mm | [B10](../../../functional_block_connector_terminal/example/example_0071/README.md) |
| [VOUT1 rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C4 · 10uF | [B11](../../../functional_block_power_supply_bypass/example/example_0489/README.md) |
| [VOUT0 rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C5 · 10uF | [B12](../../../functional_block_power_supply_bypass/example/example_0490/README.md) |
| [Transient suppression](../../../../navigation/functional_block/protection/transient_suppression/README.md) | 2 × H12VND5U | [B13](../../../functional_block_protection_transient_suppression/example/example_0004/README.md), [B14](../../../functional_block_protection_transient_suppression/example/example_0005/README.md) |
<!-- pattern-examples:end -->
