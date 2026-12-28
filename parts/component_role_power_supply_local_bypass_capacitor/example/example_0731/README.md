<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun Qwiic Soil Moisture Sensor

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0731 · c89b5c

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_zio_qwiic_soil_moisture_sensor_spark_fun_qwiic_soil_moisture_sensor_current/README.md) · [Board pattern](../../../board_pattern_sensor_breakout_i2c/example/example_0271/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_zio_qwiic_soil_moisture_sensor_spark_fun_qwiic_soil_moisture_sensor_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 100nF ±10% 50V | 1 → GND, 2 → +3V3 | Inferred association with U1 at VCC on +3V3 | [B5](../../../functional_block_controller_microcontroller_attiny85/example/example_0013/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
