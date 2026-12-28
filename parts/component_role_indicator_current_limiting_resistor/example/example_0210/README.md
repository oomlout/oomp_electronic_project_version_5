<!-- atlas-category:start -->
# LED current-limiting resistor · Adafruit Feather 328 P

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0210 · 44504f

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_adafruit_adafruit_feather_328_p_pcb_adafruit_feather_328_p_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_feather_328_p_pcb_adafruit_feather_328_p_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R7 | 1K | 1 → Net-(D1-PadA), 2 → VBUS | Only D1 and R7 share Net-(D1-PadA) | [B8](../../../functional_block_indicator_activity/example/example_0098/README.md) |
| R10 | 1K | 1 → D13/SCK, 2 → Net-(D3-PadA) | Only D3 and R10 share Net-(D3-PadA) | [B7](../../../functional_block_indicator_activity/example/example_0097/README.md) |
| R6 | 1K | 1 → Net-(D5-PadA), 2 → VBUS | Only D5 and R6 share Net-(D5-PadA) | [B9](../../../functional_block_indicator_activity/example/example_0099/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
