<!-- pattern-examples:start -->
# SMT Datalogger Shield · example_0004

[board_pattern_data_logger_rtc](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_data_logger_shield_smt_datalogger_shield_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e3337b)

[<img src="../../../oomp_project_github_adafruit_data_logger_shield_smt_datalogger_shield_current/oomp_normalized/presentation/module_square.svg" width="540" alt="e3337b modules">](../../../oomp_project_github_adafruit_data_logger_shield_smt_datalogger_shield_current/README.md#inside-the-board)

Source · adafruit · e3337b · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_data_logger_shield_smt_datalogger_shield_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Realtime](../../../../navigation/functional_block/clock/realtime/ds1307/README.md) | U4 · DS1307 | [B1](../../../functional_block_clock_realtime_ds1307/example/example_0006/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | 2 × red · green | [B2](../../../functional_block_indicator_activity/example/example_0306/README.md), [B4](../../../functional_block_indicator_activity/example/example_0307/README.md), [B5](../../../functional_block_indicator_activity/example/example_0308/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | LED4 · green | [B3](../../../functional_block_indicator_status_power/example/example_0125/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R1 · 2.2K | [B6](../../../functional_block_communication_i2c_pullups/example/example_0077/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/rt9193/README.md) | U3 · RT9193-33<br>Input bypass C5 · Input bypass C6 · Output bypass C8 | [B7](../../../functional_block_power_supply_linear_regulator_rt9193/example/example_0006/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R5 · 10K | [B8](../../../functional_block_analog_rail_bias/example/example_0466/README.md) |
| [Arduino shield](../../../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | U1 · 32 pads · 2.54 mm | [B9](../../../functional_block_connector_arduino/example/example_0023/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | 4 pads · 2.54 mm · 6 pads · 2.54 mm | [B10](../../../functional_block_connector_header/example/example_1132/README.md), [B13](../../../functional_block_connector_header/example/example_1135/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | 2 × 8 pads · 2.54 mm | [B11](../../../functional_block_connector_header/example/example_1133/README.md), [B15](../../../functional_block_connector_header/example/example_1137/README.md) |
| [Select and LEDs header](../../../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | JP3 · 3 pads · 2.54 mm | [B12](../../../functional_block_connector_header/example/example_1134/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | 6 pads · 2.54 mm · 2 pads · 2.54 mm | [B14](../../../functional_block_connector_header/example/example_1136/README.md), [B16](../../../functional_block_connector_header/example/example_1138/README.md) |
| [74hc4050](../../../../navigation/functional_block/level_translation/integrated/74hc4050/README.md) | U2 · 4050 | [B17](../../../functional_block_level_translation_integrated_74hc4050/example/example_0032/README.md) |
| [Removable](../../../../navigation/functional_block/memory/removable/README.md) | U$2 · SDMMC06132 | [B18](../../../functional_block_memory_removable/example/example_0051/README.md) |
| [+3V3 rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C7 · 0.1uF | [B19](../../../functional_block_power_supply_bypass/example/example_0736/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | RESET0 · Reset | [B20](../../../functional_block_programming_reset/example/example_0061/README.md) |
<!-- pattern-examples:end -->
