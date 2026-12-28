<!-- pattern-examples:start -->
# Datalogger Shield · example_0003

[board_pattern_data_logger_rtc](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_data_logger_shield_datalogger_shield_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92bf95)

[<img src="../../../oomp_project_github_adafruit_data_logger_shield_datalogger_shield_current/oomp_normalized/presentation/module_square.svg" width="540" alt="92bf95 modules">](../../../oomp_project_github_adafruit_data_logger_shield_datalogger_shield_current/README.md#inside-the-board)

Source · adafruit · 92bf95 · partial

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_data_logger_shield_datalogger_shield_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Realtime](../../../../navigation/functional_block/clock/realtime/ds1307/README.md) | IC2 · DS1307 | [B1](../../../functional_block_clock_realtime_ds1307/example/example_0004/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | green · red | [B2](../../../functional_block_indicator_activity/example/example_0212/README.md), [B3](../../../functional_block_indicator_activity/example/example_0213/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R1 · 2.2K | [B4](../../../functional_block_communication_i2c_pullups/example/example_0052/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/mcp1700/README.md) | IC1 · MCP1700-330<br>Input bypass C1 · Output bypass C3 | [B5](../../../functional_block_power_supply_linear_regulator_mcp1700/example/example_0001/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R5 · 10K | [B6](../../../functional_block_analog_rail_bias/example/example_0427/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | JP12 · 3v jumper | [B7](../../../functional_block_configuration_strap/example/example_0214/README.md) |
| [Arduino shield](../../../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | U$1 · 28 pads · 2.54 mm | [B8](../../../functional_block_connector_arduino/example/example_0016/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | 2 × 8 pads · 2.54 mm | [B9](../../../functional_block_connector_header/example/example_0717/README.md), [B13](../../../functional_block_connector_header/example/example_0721/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | 4 pads · 2.54 mm · 6 pads · 2.54 mm | [B10](../../../functional_block_connector_header/example/example_0718/README.md), [B11](../../../functional_block_connector_header/example/example_0719/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | 6 pads · 2.54 mm · 2 pads · 2.54 mm | [B12](../../../functional_block_connector_header/example/example_0720/README.md), [B15](../../../functional_block_connector_header/example/example_0723/README.md) |
| [Indicator taps header](../../../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | JP11 · 2 pads · 2.54 mm | [B14](../../../functional_block_connector_header/example/example_0722/README.md) |
| [SPI header](../../../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | JP1 · 4 pads · 2.54 mm | [B16](../../../functional_block_connector_header/example/example_0724/README.md) |
| [Buffer](../../../../navigation/functional_block/logic/buffer/README.md) | IC3 · 74125N-LARDO | [B17](../../../functional_block_logic_buffer/example/example_0015/README.md) |
| [Removable](../../../../navigation/functional_block/memory/removable/README.md) | U$2 · SDMMC06132 | [B18](../../../functional_block_memory_removable/example/example_0033/README.md) |
| [+5V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C2 · 0.1uF | [B19](../../../functional_block_power_supply_bypass/example/example_0538/README.md) |
| [+3V3 rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C4 · 100uF/6V | [B20](../../../functional_block_power_supply_bypass/example/example_0539/README.md) |
| [Debug port](../../../../navigation/functional_block/programming/debug_port/README.md) | ICSP0 · ICSP | [B21](../../../functional_block_programming_debug_port/example/example_0008/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | RESET0 · Reset | [B22](../../../functional_block_programming_reset/example/example_0052/README.md) |
<!-- pattern-examples:end -->
