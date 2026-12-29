<!-- atlas-category:start -->
# Output bypass capacitor · reCamera S101 OV5647 v1.1

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0640 · 0151a1

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_seeed_studio_oshw_re_camera_series_re_camera_s101_current/README.md) · [Board pattern](../../../board_pattern_interface_camera/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_seeed_studio_oshw_re_camera_series_re_camera_s101_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C11 | 100nF | 1 → CAM_2V8, 2 → GND | Recorded association with U1 at OUT on CAM_2V8 | [B3](../../../functional_block_power_supply_linear_regulator_2_8_volt_sgm2036/example/example_0001/README.md) |
| C6 | 10uF | 1 → CAM_2V8, 2 → GND | Recorded association with U1 at OUT on CAM_2V8 | [B3](../../../functional_block_power_supply_linear_regulator_2_8_volt_sgm2036/example/example_0001/README.md) |
| C13 | 100nF | 1 → CAM_1V5, 2 → GND | Recorded association with U2 at OUT on CAM_1V5 | [B4](../../../functional_block_power_supply_linear_regulator_1_5_volt_sgm2036/example/example_0001/README.md) |
| C14 | 10uF | 1 → CAM_1V5, 2 → GND | Recorded association with U2 at OUT on CAM_1V5 | [B4](../../../functional_block_power_supply_linear_regulator_1_5_volt_sgm2036/example/example_0001/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
