<!-- atlas-category:start -->
# Output bypass capacitor · Li Po Charger Booster5 V1 A

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0198 · 4dc58d

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_li_po_charger_booster_5_v_1_a_li_po_charger_booster5_v1_a_current/README.md) · [Board pattern](../../../board_pattern_battery_charger_boost/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_li_po_charger_booster_5_v_1_a_li_po_charger_booster5_v1_a_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 22uF | 1 → VCC, 2 → GND | Recorded association with U2 at OUT on VCC | [B2](../../../functional_block_power_supply_switching_converter_boost_pam2401/example/example_0001/README.md) |
| C2 | 22uF | 1 → VCC, 2 → GND | Recorded association with U2 at OUT on VCC | [B2](../../../functional_block_power_supply_switching_converter_boost_pam2401/example/example_0001/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
