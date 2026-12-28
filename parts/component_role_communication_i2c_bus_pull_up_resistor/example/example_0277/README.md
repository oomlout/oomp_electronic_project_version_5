<!-- atlas-category:start -->
# I²C bus pull-up resistor · Datalogger Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0277 · 92bf95

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_adafruit_data_logger_shield_datalogger_shield_current/README.md) · [Board pattern](../../../board_pattern_data_logger_rtc/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_data_logger_shield_datalogger_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 2.2K | 1 → +5V, 2 → RTC_SCL | Direct pull-up to +5V | [B4](../../../functional_block_communication_i2c_pullups/example/example_0052/README.md) |
| R2 | 2.2K | 1 → +5V, 2 → RTC_SDA | Direct pull-up to +5V | [B4](../../../functional_block_communication_i2c_pullups/example/example_0052/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
