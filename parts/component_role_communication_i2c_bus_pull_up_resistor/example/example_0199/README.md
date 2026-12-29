<!-- atlas-category:start -->
# I²C bus pull-up resistor · Spark Fun Photon Weather Shield

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0199 · 6d244f

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_photon_weather_shield_spark_fun_photon_weather_shield_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_weather/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_photon_weather_shield_spark_fun_photon_weather_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 10K | 1 → SDA, 2 → N$6 | Optional via SJ1 to 3.3V. Jumper state unknown | [B4](../../../functional_block_communication_i2c_pullups/example/example_0207/README.md) |
| R3 | 10K | 1 → SCL, 2 → N$3 | Optional via SJ1 to 3.3V. Jumper state unknown | [B4](../../../functional_block_communication_i2c_pullups/example/example_0207/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
