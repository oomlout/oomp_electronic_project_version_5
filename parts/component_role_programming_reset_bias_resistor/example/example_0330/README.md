<!-- atlas-category:start -->
# Reset bias resistor · Microtouch

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0330 · ea755f

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_adafruit_adafruit_microtouch_microtouch_current/README.md) · [Board pattern](../../../board_pattern_controller_touchscreen/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_microtouch_microtouch_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R15 | 10k | 1 → VCC, 2 → RESET | Reset connected to VCC | [B31](../../../functional_block_programming_reset_bias/example/example_0071/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
