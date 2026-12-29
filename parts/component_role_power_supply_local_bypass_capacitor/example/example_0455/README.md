<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit ISM330 DHCX + LIS3 MDL Feather Wing

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0455 · 7bcdbe

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ism330_dhcx_lis3_mdl_feather_wing_pcb_adafruit_ism330_dhcx_lis3_mdl_feather_wing_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_imu_nine_axis/example/example_0012/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ism330_dhcx_lis3_mdl_feather_wing_pcb_adafruit_ism330_dhcx_lis3_mdl_feather_wing_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C5 | 1uF | 1 → 3.3V, 2 → GND | Recorded association with IC1 at VDDIO on 3.3V | [B5](../../../functional_block_sensor_motion_lis3mdl/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
