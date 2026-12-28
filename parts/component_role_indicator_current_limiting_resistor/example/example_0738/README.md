<!-- atlas-category:start -->
# LED current-limiting resistor · Adafruit MPR121 Q QT

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0738 · e253fa

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_adafruit_adafruit_mpr121_pcb_adafruit_mpr121_q_qt_current/README.md) · [Board pattern](../../../board_pattern_input_touch/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_mpr121_pcb_adafruit_mpr121_q_qt_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R7 | 1K | 1 → Net-(D1-PadA), 2 → 3.3V | Only D1 and R7 share Net-(D1-PadA) | [B5](../../../functional_block_indicator_activity/example/example_0304/README.md) |
| R9 | 10K | 1 → 3.3V, 2 → Net-(D2-PadA) | Only D2 and R9 share Net-(D2-PadA) | [B4](../../../functional_block_indicator_status_power/example/example_0072/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
