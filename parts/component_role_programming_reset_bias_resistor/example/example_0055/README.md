<!-- atlas-category:start -->
# Reset bias resistor · Adafruit CP2105 Friend

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0055 · 29f99e

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_adafruit_adafruit_cp2105_friend_pcb_adafruit_cp2105_friend_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_uart/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_cp2105_friend_pcb_adafruit_cp2105_friend_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R7 | 47K | 1 → RST, 2 → 3.3V | Reset connected to 3.3V | [B14](../../../functional_block_programming_reset_bias/example/example_0014/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
