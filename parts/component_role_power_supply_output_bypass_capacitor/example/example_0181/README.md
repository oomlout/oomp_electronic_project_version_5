<!-- atlas-category:start -->
# Output bypass capacitor · Adafruit Feather M0 Wi Fi

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0181 · 48b7ab

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_adafruit_feather_m0_wi_fi_winc1500_pcb_adafruit_feather_m0_wi_fi_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_samd/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_feather_m0_wi_fi_winc1500_pcb_adafruit_feather_m0_wi_fi_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C7 | 1uF | 1 → +3V3, 2 → GND | Recorded association with U2 at OUT on +3V3 | [B9](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0038/README.md) |
| C8 | 10µF | 1 → +3V3, 2 → GND | Recorded association with U2 at OUT on +3V3 | [B9](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0038/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
