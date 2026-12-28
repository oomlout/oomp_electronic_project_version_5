<!-- atlas-category:start -->
# LED current-limiting resistor · Adafruit STEMMA Analog SPDT Switch

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0435 · 8776b1

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_adafruit_adafruit_stemma_analog_spdt_switch_pcb_adafruit_stemma_analog_spdt_switch_current/README.md) · [Board pattern](../../../board_pattern_analog_switch/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_stemma_analog_spdt_switch_pcb_adafruit_stemma_analog_spdt_switch_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 10K | 1 → Net-(D1-PadA), 2 → Net-(R1-Pad2) | Only D1 and R1 share Net-(D1-PadA) | [B2](../../../functional_block_indicator_activity/example/example_0186/README.md) |
| R3 | 47K | 1 → Net-(D2-PadA), 2 → Net-(R3-Pad2) | Only D2 and R3 share Net-(D2-PadA) | [B1](../../../functional_block_indicator_status_power/example/example_0064/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
