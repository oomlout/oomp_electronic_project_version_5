<!-- atlas-category:start -->
# LED current-limiting resistor · IOIO OTG

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0064 · 149812

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_ioio_otg_ioio_otg_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_pic24/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_ioio_otg_ioio_otg_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R7 | 750 | 1 → Net-(D3-PadA), 2 → 3.3V | Only D3 and R7 share Net-(D3-PadA) | [B2](../../../functional_block_indicator_activity/example/example_0387/README.md) |
| R9 | 1.6K | 1 → Net-(D5-PadA), 2 → 5V | Only D5 and R9 share Net-(D5-PadA) | [B1](../../../functional_block_indicator_status_power/example/example_0169/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
