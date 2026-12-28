<!-- atlas-category:start -->
# I²C bus pull-up resistor · SMT Datalogger Shield Rev B

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0061 · 20dabe

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_adafruit_data_logger_shield_smt_datalogger_shield_rev_b_current/README.md) · [Board pattern](../../../board_pattern_data_logger_rtc/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_data_logger_shield_smt_datalogger_shield_rev_b_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 2.2K | 1 → VDDIO, 2 → SCL | Direct pull-up to VDDIO | [B8](../../../functional_block_communication_i2c_bias/example/example_0001/README.md) |
| R2 | 2.2K | 1 → VDDIO, 2 → SDA | Direct pull-up to VDDIO | [B9](../../../functional_block_communication_i2c_bias/example/example_0002/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
