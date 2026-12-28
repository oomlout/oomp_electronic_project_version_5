<!-- atlas-category:start -->
# Output bypass capacitor · ESP8266 Thing Dev 4 H

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0591 · f32cdc

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_esp8266_thing_dev_4_h_esp8266_thing_dev_4_h_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_wireless/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_esp8266_thing_dev_4_h_esp8266_thing_dev_4_h_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C6 | 2.2uF | 1 → VCC, 2 → GND | Recorded association with U1 at OUT on VCC | [B7](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0151/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
