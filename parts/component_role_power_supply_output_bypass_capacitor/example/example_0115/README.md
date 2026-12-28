<!-- atlas-category:start -->
# Output bypass capacitor · esp8266 ir blaster

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0115 · 2e3b1e

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_esp8266_wi_fi_ir_blaster_esp8266_ir_blaster_current/README.md) · [Board pattern](../../../board_pattern_remote_control_infrared/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_esp8266_wi_fi_ir_blaster_esp8266_ir_blaster_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C4 | 2.2uF | 1 → 3.3V, 2 → GND | Recorded association with U3 at OUT on 3.3V | [B6](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0087/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
