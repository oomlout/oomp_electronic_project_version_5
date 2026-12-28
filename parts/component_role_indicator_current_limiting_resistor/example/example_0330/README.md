<!-- atlas-category:start -->
# LED current-limiting resistor · Arduino Fio

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0330 · 683280

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_arduino_fio_arduino_fio_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_xbee/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_arduino_fio_arduino_fio_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 1k | 1 → SCK, 2 → Net-(D1-PadA) | Only D1 and R1 share Net-(D1-PadA) | [B4](../../../functional_block_indicator_activity/example/example_0590/README.md) |
| R2 | 1k | 1 → Net-(D2-PadA), 2 → Net-(TP1-1) | Only D2 and R2 share Net-(D2-PadA) | [B3](../../../functional_block_indicator_activity/example/example_0589/README.md) |
| R3 | 1k | 1 → Net-(D3-PadA), 2 → Net-(TP2-1) | Only D3 and R3 share Net-(D3-PadA) | [B5](../../../functional_block_indicator_activity/example/example_0591/README.md) |
| R9 | 470 | 1 → Net-(U1-STAT), 2 → Net-(D4-PadC) | Only D4 and R9 share Net-(D4-PadC) | [B6](../../../functional_block_indicator_activity/example/example_0592/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
