<!-- atlas-category:start -->
# LED current-limiting resistor · Adafruit Proto Doubler Pi Cowbell

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0484 · 95be97

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_adafruit_adafruit_proto_doubler_pi_cowbell_pcb_adafruit_proto_doubler_pi_cowbell_current/README.md) · [Board pattern](../../../board_pattern_carrier_picowbell/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_proto_doubler_pi_cowbell_pcb_adafruit_proto_doubler_pi_cowbell_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 4.7K | 1 → Net-(LED1-PadC), 2 → Net-(U1-STAT) | Only LED1 and R1 share Net-(LED1-PadC) | [B4](../../../functional_block_indicator_status_charge/example/example_0007/README.md) |
| R2 | 22K | 1 → Net-(LED2-PadA), 2 → Net-(U1-STAT) | Only LED2 and R2 share Net-(LED2-PadA) | [B4](../../../functional_block_indicator_status_charge/example/example_0007/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
