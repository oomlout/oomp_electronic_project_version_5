<!-- atlas-category:start -->
# LED current-limiting resistor · Adafruit High Voltage UPDI Friend

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0590 · b4da2b

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_adafruit_adafruit_high_voltage_updi_friend_pcb_adafruit_high_voltage_updi_friend_current/README.md) · [Board pattern](../../../board_pattern_programmer_updi/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_high_voltage_updi_friend_pcb_adafruit_high_voltage_updi_friend_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 470 | 1 → Net-(D1-PadA), 2 → Net-(U1-TNW) | Only D1 and R1 share Net-(D1-PadA) | [B5](../../../functional_block_indicator_activity/example/example_0262/README.md) |
| R2 | 10K | 1 → Net-(D2-PadA), 2 → VDDIO | Only D2 and R2 share Net-(D2-PadA) | [B4](../../../functional_block_indicator_status_power/example/example_0034/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
