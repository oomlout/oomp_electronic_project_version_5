<!-- atlas-category:start -->
# LED current-limiting resistor · Adafruit Flora BLE Friend

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0694 · d4e9a3

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_adafruit_adafruit_flora_bluefruit_le_pcb_adafruit_flora_ble_friend_current/README.md) · [Board pattern](../../../board_pattern_radio_bluetooth/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_flora_bluefruit_le_pcb_adafruit_flora_ble_friend_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 2K | 1 → MODE_LED, 2 → Net-(D1-PadA) | Only D1 and R1 share Net-(D1-PadA) | [B5](../../../functional_block_indicator_activity/example/example_0295/README.md) |
| R2 | 2K | 1 → CONN_LED, 2 → Net-(D2-PadA) | Only D2 and R2 share Net-(D2-PadA) | [B4](../../../functional_block_indicator_activity/example/example_0294/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
