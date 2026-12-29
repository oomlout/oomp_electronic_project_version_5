<!-- atlas-category:start -->
# Reset bias resistor · Adafruit Crickit for Circuit Playground

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0249 · af2ccb

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_adafruit_adafruit_crickit_pcbs_adafruit_crickit_for_circuit_playground_current/README.md) · [Board pattern](../../../board_pattern_controller_robotics/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_crickit_pcbs_adafruit_crickit_for_circuit_playground_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R17 | 264K | 1 → ~{RESET}, 2 → VDD | Reset connected to VDD | [B64](../../../functional_block_programming_reset_bias/example/example_0054/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
