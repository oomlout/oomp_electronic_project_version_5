<!-- atlas-category:start -->
# LED current-limiting resistor · esp32 thing

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0487 · 968dca

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_esp32_thing_esp32_thing_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp32/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_esp32_thing_esp32_thing_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R3 | 1K | 1 → V_USB, 2 → Net-(D1-PadA) | Only D1 and R3 share Net-(D1-PadA) | [B7](../../../functional_block_indicator_activity/example/example_0728/README.md) |
| R4 | 1K | 1 → Net-(R4-Pad1), 2 → Net-(D3-PadA) | Only D3 and R4 share Net-(D3-PadA) | [B6](../../../functional_block_indicator_status_power/example/example_0285/README.md) |
| R8 | 330 | 1 → GND, 2 → Net-(D4-PadC) | Only D4 and R8 share Net-(D4-PadC) | [B5](../../../functional_block_indicator_activity/example/example_0727/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
