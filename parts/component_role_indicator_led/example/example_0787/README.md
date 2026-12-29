<!-- atlas-category:start -->
# Indicator LED · Spark Fun Air Quality ENS160

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0787 · d8e676

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_indoor_air_quality_sensor_ens160_spark_fun_air_quality_ens160_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_air_quality/example/example_0012/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_indoor_air_quality_sensor_ens160_spark_fun_air_quality_ens160_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D1 | RED | A → Net-(D1-PadA), C → Net-(D1-PadC) | Two-terminal LED in an indicator circuit | [B3](../../../functional_block_indicator_status_power/example/example_0355/README.md) |
| LED0 | JUMPER-SMT_2_NC_TRACE_SILK | 1 → GND, 2 → Net-(D1-PadC) | Two-terminal LED in an indicator circuit | [B3](../../../functional_block_indicator_status_power/example/example_0355/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
