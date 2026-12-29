<!-- atlas-category:start -->
# Local bypass capacitor · RedFly-Shield_v11

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0949 · db3c16

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_watterott_red_fly_shield_red_fly_shield_current/README.md) · [Board pattern](../../../board_pattern_radio_wifi/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_watterott_red_fly_shield_red_fly_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C5 | 100nF | 1 → +3V3, 2 → GND | Recorded association with IC1 at VCC on +3V3 | [B2](../../../functional_block_interface_buffer/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
