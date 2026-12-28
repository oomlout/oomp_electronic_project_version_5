<!-- atlas-category:start -->
# Reset bias resistor · Big Easy Driver

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0154 · 6aaae5

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_big_easy_driver_big_easy_driver_current/README.md) · [Board pattern](../../../board_pattern_driver_stepper/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_big_easy_driver_big_easy_driver_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R5 | 20K | 1 → RESET, 2 → VCC | Reset connected to VCC | [B39](../../../functional_block_programming_reset_bias/example/example_0118/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
