<!-- atlas-category:start -->
# Regulating element · HDMI-Display_v11

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0844 · dce910

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_watterott_hdmi_adapter_hdmi_display_current/README.md) · [Board pattern](../../../board_pattern_display_hdmi/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_watterott_hdmi_adapter_hdmi_display_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC5 | LDO-TS1117CW-3V3 | 1 → GND, 2 → 3VOUT, 3 → +5V, 4 → 3VOUT | Primary device in power supply/linear regulator/3 3 volt | [B8](../../../functional_block_power_supply_linear_regulator_3_3_volt/example/example_0002/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
