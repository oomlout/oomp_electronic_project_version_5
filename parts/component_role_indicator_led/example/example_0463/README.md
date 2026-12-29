<!-- atlas-category:start -->
# Indicator LED · Qwiic Spectral Sensor AS726x

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0463 · 80ec79

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_spectral_sensor_as726_x_qwiic_spectral_sensor_as726x_current/README.md) · [Board pattern](../../../board_pattern_sensor_optical_spectral/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_spectral_sensor_as726_x_qwiic_spectral_sensor_as726x_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D1 | BLUE | A → 3.3V, C → Net-(U1-LED_IND) | Two-terminal LED in an indicator circuit | [B10](../../../functional_block_indicator_status/example/example_0400/README.md) |
| D2 | White, 60mA | A → Net-(D2-PadA), C → LED_DRV | Two-terminal LED in an indicator circuit | [B12](../../../functional_block_indicator_status/example/example_0402/README.md) |
| D4 | Incandescent | A → 3.3V, K → LED_DRV | Two-terminal LED in an indicator circuit | [B11](../../../functional_block_indicator_status/example/example_0401/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
