<!-- atlas-category:start -->
# LED current-limiting resistor · Gram Piano

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0646 · c5c9af

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_gram_piano_gram_piano_current/README.md) · [Board pattern](../../../board_pattern_audio_piano/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_gram_piano_gram_piano_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R10 | 330 | P$1 → GND, P$2 → N$5 | Only LED1 and R10 share N$5 | [B4](../../../functional_block_indicator_activity/example/example_0836/README.md) |
| R12 | 330 | P$1 → GND, P$2 → N$1 | Only LED2 and R12 share N$1 | [B5](../../../functional_block_indicator_status_power/example/example_0318/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
