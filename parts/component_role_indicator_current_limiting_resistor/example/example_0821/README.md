<!-- atlas-category:start -->
# LED current-limiting resistor · Adafruit Proto Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0821 · fd2db5

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_adafruit_adafruit_proto_shield_pcb_adafruit_proto_shield_current/README.md) · [Board pattern](../../../board_pattern_prototype_shield/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_proto_shield_pcb_adafruit_proto_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | R-US_0207/5V | 1 → N$8, 2 → N$16 | Only LED1 and R1 share N$8 | [B1](../../../functional_block_indicator_activity/example/example_0341/README.md) |
| R2 | R-US_0207/5V | 1 → N$41, 2 → N$40 | Only LED2 and R2 share N$41 | [B2](../../../functional_block_indicator_activity/example/example_0342/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
