<!-- atlas-category:start -->
# LED current-limiting resistor · picodvi

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0036 · 0d6455

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_adafruit_pico_dvi_picodvi_current/README.md) · [Board pattern](../../../board_pattern_unclassified_pcb_only/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_pico_dvi_picodvi_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R6 | 2k2 | 1 → /USER_LED_BUTTON, 2 → Net-(D1-Pad2) | Only D1 and R6 share Net-(D1-Pad2) | [B8](../../../functional_block_indicator_status/example/example_0105/README.md) |
| R11 | 2k2 | 1 → +3V3, 2 → Net-(D2-Pad2) | Only D2 and R11 share Net-(D2-Pad2) | [B9](../../../functional_block_indicator_status/example/example_0106/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
