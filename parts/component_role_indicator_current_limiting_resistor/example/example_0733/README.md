<!-- atlas-category:start -->
# LED current-limiting resistor · Adafruit Feather Zero BLE

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0733 · df88bd

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_adafruit_adafruit_feather_m0_bluefruit_le_pcb_adafruit_feather_zero_ble_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_samd/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_feather_m0_bluefruit_le_pcb_adafruit_feather_zero_ble_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R4 | 2.2K | 1 → MODE, 2 → Net-(D2-PadA) | Only D2 and R4 share Net-(D2-PadA) | [B6](../../../functional_block_indicator_activity/example/example_0291/README.md) |
| R10 | 2.2K | 1 → CONNECTED, 2 → Net-(D3-PadA) | Only D3 and R10 share Net-(D3-PadA) | [B4](../../../functional_block_indicator_activity/example/example_0290/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
