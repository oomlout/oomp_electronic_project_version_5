<!-- atlas-category:start -->
# LED current-limiting resistor · Menta

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0545 · a8a860

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_adafruit_adafruit_menta_pcb_menta_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0022/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_menta_pcb_menta_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 1.0 K | 1 → +5V, 2 → N$3 | Only D2 and R2 share N$3 | [B3](../../../functional_block_indicator_status_power/example/example_0087/README.md) |
| R3 | 1.0 K | 1 → SCK, 2 → N$4 | Only D3 and R3 share N$4 | [B2](../../../functional_block_indicator_activity/example/example_0237/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
