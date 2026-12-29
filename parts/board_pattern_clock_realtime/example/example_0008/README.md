<!-- pattern-examples:start -->
# Adafruit DS3231 STEMMA QT · example_0008

[board_pattern_clock_realtime](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_ds3231_precision_rtc_breakout_pcb_adafruit_ds3231_stemma_qt_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4afe56)

[<img src="../../../oomp_project_github_adafruit_adafruit_ds3231_precision_rtc_breakout_pcb_adafruit_ds3231_stemma_qt_current/oomp_normalized/presentation/module_square.svg" width="540" alt="4afe56 modules">](../../../oomp_project_github_adafruit_adafruit_ds3231_precision_rtc_breakout_pcb_adafruit_ds3231_stemma_qt_current/README.md#inside-the-board)

Source · adafruit · 4afe56 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_ds3231_precision_rtc_breakout_pcb_adafruit_ds3231_stemma_qt_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN3 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0064/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · GREEN | [B2](../../../functional_block_indicator_status_power/example/example_0040/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R1 · 10k | [B3](../../../functional_block_communication_i2c_pullups/example/example_0025/README.md) |
| [Realtime](../../../../navigation/functional_block/clock/realtime/ds3231/README.md) | IC2 · DS3231/SO<br>Local bypass C3 (inferred) | [B4](../../../functional_block_clock_realtime_ds3231/example/example_0002/README.md), [B7](../../../functional_block_power_supply_bypass/example/example_0680/README.md) |
| [Coin cell](../../../../navigation/functional_block/battery/coin_cell/README.md) | B1 · CR1220 | [B5](../../../functional_block_battery_coin_cell/example/example_0007/README.md) |
| [VCC rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C5 · 0.1uF | [B6](../../../functional_block_power_supply_bypass/example/example_0679/README.md) |
<!-- pattern-examples:end -->
