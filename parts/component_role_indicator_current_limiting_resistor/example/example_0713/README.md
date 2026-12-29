<!-- atlas-category:start -->
# LED current-limiting resistor · Sparkfun Adjustable Li Po Charger

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0713 · d98f4f

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_adjustable_lipo_charger_sparkfun_adjustable_li_po_charger_current/README.md) · [Board pattern](../../../board_pattern_power_battery_charger/example/example_0029/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_adjustable_lipo_charger_sparkfun_adjustable_li_po_charger_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R8 | 330 | 1 → N$1, 2 → N$8 | Only D1 and R8 share N$8 | [B3](../../../functional_block_indicator_status_charge/example/example_0019/README.md) |
| R9 | 470 | 1 → N$12, 2 → VCC | Only D2 and R9 share N$12 | [B4](../../../functional_block_indicator_status_power/example/example_0336/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
