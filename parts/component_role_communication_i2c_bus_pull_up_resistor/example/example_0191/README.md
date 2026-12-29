<!-- atlas-category:start -->
# I²C bus pull-up resistor · Spark Fun Lipo Fuel Gauge

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0191 · 67f5ca

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_lipo_fuel_gauge_spark_fun_lipo_fuel_gauge_current/README.md) · [Board pattern](../../../board_pattern_power_battery_fuel_gauge/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_lipo_fuel_gauge_spark_fun_lipo_fuel_gauge_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R5 | 2.2k | 1 → SCL, 2 → Net-(I2C0-Pad1) | Optional via I2C0 to VCC. Jumper state unknown | [B3](../../../functional_block_communication_i2c_pullups/example/example_0202/README.md) |
| R6 | 2.2k | 1 → SDA, 2 → Net-(I2C0-Pad3) | Optional via I2C0 to VCC. Jumper state unknown | [B3](../../../functional_block_communication_i2c_pullups/example/example_0202/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
