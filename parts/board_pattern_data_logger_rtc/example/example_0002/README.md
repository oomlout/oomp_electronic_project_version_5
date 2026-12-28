<!-- pattern-examples:start -->
# SMT Datalogger Shield Rev C · example_0002

[board_pattern_data_logger_rtc](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_data_logger_shield_smt_datalogger_shield_rev_c_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=74b4f3)

[<img src="../../../oomp_project_github_adafruit_data_logger_shield_smt_datalogger_shield_rev_c_current/oomp_normalized/presentation/module_square.svg" width="540" alt="74b4f3 modules">](../../../oomp_project_github_adafruit_data_logger_shield_smt_datalogger_shield_rev_c_current/README.md#inside-the-board)

Source · adafruit · 74b4f3 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_data_logger_shield_smt_datalogger_shield_rev_c_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Realtime](../../../../navigation/functional_block/clock/realtime/pcf8523/README.md) | IC1 · PCF8523T<br>Local bypass C1 | [B1](../../../functional_block_clock_realtime_pcf8523/example/example_0005/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | 2 × red · green | [B2](../../../functional_block_indicator_activity/example/example_0039/README.md), [B4](../../../functional_block_indicator_activity/example/example_0040/README.md), [B5](../../../functional_block_indicator_activity/example/example_0041/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | LED4 · green | [B3](../../../functional_block_indicator_status_power/example/example_0017/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/mic5225/README.md) | U3 · MIC5225-3.3<br>Input bypass C5 · Input bypass C6 · Output bypass C8 | [B6](../../../functional_block_power_supply_linear_regulator_mic5225/example/example_0007/README.md) |
| [I2c bias](../../../../navigation/functional_block/communication/i2c_bias/README.md) | 2 × 10K | [B7](../../../functional_block_communication_i2c_bias/example/example_0003/README.md), [B8](../../../functional_block_communication_i2c_bias/example/example_0004/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | R5 · 10K | [B9](../../../functional_block_analog_resistor/example/example_0099/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 5 × SOLDERJUMPER · SOLDERJUMPERCLOSED + 1 more | [B10](../../../functional_block_configuration_strap/example/example_0048/README.md), [B11](../../../functional_block_configuration_strap/example/example_0049/README.md), [B12](../../../functional_block_configuration_strap/example/example_0050/README.md), [B13](../../../functional_block_configuration_strap/example/example_0051/README.md), [B14](../../../functional_block_configuration_strap/example/example_0052/README.md), [B15](../../../functional_block_configuration_strap/example/example_0053/README.md), [B16](../../../functional_block_configuration_strap/example/example_0054/README.md) |
| [Arduino shield](../../../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | M1 · 38 pads · 2.54 mm | [B17](../../../functional_block_connector_arduino/example/example_0013/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | 4 pads · 2.54 mm · 6 pads · 2.54 mm | [B18](../../../functional_block_connector_header/example/example_1132/README.md), [B23](../../../functional_block_connector_header/example/example_0573/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | 8 pads · 2.54 mm · 10 pads · 2.54 mm | [B19](../../../functional_block_connector_header/example/example_0571/README.md), [B20](../../../functional_block_connector_header/example/example_0572/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/README.md) | JP5 · 1 pads | [B21](../../../functional_block_connector_header/example/example_0424/README.md) |
| [LED contacts header](../../../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | JP2 · 2 pads · 2.54 mm | [B22](../../../functional_block_connector_header/example/example_0172/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP9 · 6 pads · 2.54 mm | [B24](../../../functional_block_connector_header/example/example_0574/README.md) |
| [74hc4050](../../../../navigation/functional_block/level_translation/integrated/74hc4050/README.md) | U2 · 4050 | [B25](../../../functional_block_level_translation_integrated_74hc4050/example/example_0032/README.md) |
| [Removable](../../../../navigation/functional_block/memory/removable/README.md) | U$2 · SDMMC06132 | [B26](../../../functional_block_memory_removable/example/example_0051/README.md) |
| [+3V3 rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C7 · 0.1uF | [B27](../../../functional_block_power_supply_bypass/example/example_0307/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | RESET0 · Reset | [B28](../../../functional_block_programming_reset/example/example_0046/README.md) |
<!-- pattern-examples:end -->
