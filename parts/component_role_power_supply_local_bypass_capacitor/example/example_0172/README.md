<!-- atlas-category:start -->
# Local bypass capacitor · Qwiic Spectral Sensor AS7265x

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0172 · 2e133d

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_spectral_sensor_as7265x_qwiic_spectral_sensor_as7265x_current/README.md) · [Board pattern](../../../board_pattern_sensor_optical_spectral/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_spectral_sensor_as7265x_qwiic_spectral_sensor_as7265x_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C4 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U3 at VDD on 3.3V | [B1](../../../functional_block_sensor_optical_as72652/example/example_0001/README.md) |
| C5 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with U3 at VDD on 3.3V | [B1](../../../functional_block_sensor_optical_as72652/example/example_0001/README.md) |
| C6 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U4 at VDD on 3.3V | [B2](../../../functional_block_sensor_optical_as72653/example/example_0001/README.md) |
| C7 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with U4 at VDD on 3.3V | [B2](../../../functional_block_sensor_optical_as72653/example/example_0001/README.md) |
| C2 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at VDD on 3.3V | [B10](../../../functional_block_sensor_optical_as72651/example/example_0001/README.md) |
| C3 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at VDD on 3.3V | [B10](../../../functional_block_sensor_optical_as72651/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
