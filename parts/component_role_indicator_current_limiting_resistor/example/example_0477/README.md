<!-- atlas-category:start -->
# LED current-limiting resistor · sparkfun samd21 pro breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0477 · 941068

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_samd21_dev_breakout_sparkfun_samd21_pro_breakout_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_samd21/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_samd21_dev_breakout_sparkfun_samd21_pro_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R6 | 330 | 1 → Net-(D2-PadC), 2 → CHG_STAT | Only D2 and R6 share Net-(D2-PadC) | [B5](../../../functional_block_indicator_activity/example/example_0719/README.md) |
| R7 | 330 | 1 → Net-(D3-PadA), 2 → 3.3V | Only D3 and R7 share Net-(D3-PadA) | [B6](../../../functional_block_indicator_status_power/example/example_0238/README.md) |
| R8 | 330 | 1 → Net-(D4-PadA), 2 → 3.3V | Only D4 and R8 share Net-(D4-PadA) | [B3](../../../functional_block_indicator_activity/example/example_0580/README.md) |
| R9 | 330 | 1 → Net-(D5-PadA), 2 → 3.3V | Only D5 and R9 share Net-(D5-PadA) | [B4](../../../functional_block_indicator_activity/example/example_0581/README.md) |
| R10 | 330 | 1 → Net-(D6-PadA), 2 → 3.3V | Only D6 and R10 share Net-(D6-PadA) | [B7](../../../functional_block_indicator_activity/example/example_0611/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
