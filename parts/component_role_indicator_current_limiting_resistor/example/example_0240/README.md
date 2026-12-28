<!-- atlas-category:start -->
# LED current-limiting resistor · Li Po Charger Booster5 V1 A

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0240 · 4dc58d

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_li_po_charger_booster_5_v_1_a_li_po_charger_booster5_v1_a_current/README.md) · [Board pattern](../../../board_pattern_battery_charger_boost/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_li_po_charger_booster_5_v_1_a_li_po_charger_booster5_v1_a_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R6 | 4.7k | 1 → GND, 2 → Net-(D3-PadC) | Only D3 and R6 share Net-(D3-PadC) | [B6](../../../functional_block_indicator_status_power/example/example_0212/README.md) |
| R9 | 1k | 1 → Net-(D4-PadA), 2 → 5VIN | Only D4 and R9 share Net-(D4-PadA) | [B4](../../../functional_block_indicator_status_charge/example/example_0017/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
