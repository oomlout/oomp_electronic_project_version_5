<!-- atlas-category:start -->
# Regulating element · reCamera S101 OV5647 v1.1

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0831 · 0151a1

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_seeed_studio_oshw_re_camera_series_re_camera_s101_current/README.md) · [Board pattern](../../../board_pattern_interface_camera/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_seeed_studio_oshw_re_camera_series_re_camera_s101_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | SGM2036S-2.8XXDH4G/TR | 1 → CAM_2V8, 2 → GND, 3 → Net-(U1-EN), 4 → 3V3, 5 → GND | Primary device in power supply/linear regulator/2 8 volt/sgm2036 | [B3](../../../functional_block_power_supply_linear_regulator_2_8_volt_sgm2036/example/example_0001/README.md) |
| U2 | SGM2036S-1.5XXDH4G/TR | 1 → CAM_1V5, 2 → GND, 3 → Net-(U2-EN), 4 → 3V3, 5 → GND | Primary device in power supply/linear regulator/1 5 volt/sgm2036 | [B4](../../../functional_block_power_supply_linear_regulator_1_5_volt_sgm2036/example/example_0001/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
