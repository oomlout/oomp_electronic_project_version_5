<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun Watershed Monitor

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0006 · 02bc7c

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_watershed_monitor_spark_fun_watershed_monitor_current/README.md) · [Board pattern](../../../board_pattern_data_logger_environment/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_watershed_monitor_spark_fun_watershed_monitor_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C7 | 0.1uF | 1 → VOUT, 2 → GND | Recorded association with U5 at VDDIO on VOUT | [B12](../../../functional_block_sensor_environmental_bme680/example/example_0005/README.md) |
| C8 | 0.1uF | 1 → VOUT, 2 → GND | Recorded association with U5 at VDD on VOUT | [B12](../../../functional_block_sensor_environmental_bme680/example/example_0005/README.md) |
| C17 | DNP | 1 → VOUT, 2 → GND | Recorded association with U10 at VDD on VOUT | [B13](../../../functional_block_sensor_magnetic_mmc5983/example/example_0001/README.md) |
| C11 | 0.1uF | 1 → 1.8V, 2 → GND | Recorded association with U6 at VDD on 1.8V | [B14](../../../functional_block_sensor_motion_icm20948/example/example_0001/README.md) |
| C12 | 0.1uF | 1 → 1.8V, 2 → GND | Recorded association with U6 at VDDIO on 1.8V | [B14](../../../functional_block_sensor_motion_icm20948/example/example_0001/README.md) |
| C15 | DNP | 1 → VOUT, 2 → GND | Recorded association with U9 at VDD on VOUT | [B15](../../../functional_block_sensor_motion_ism330/example/example_0001/README.md) |
| C16 | DNP | 1 → VOUT, 2 → GND | Recorded association with U9 at VDD on VOUT | [B15](../../../functional_block_sensor_motion_ism330/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
