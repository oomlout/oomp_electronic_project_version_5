<!-- atlas-category:start -->
# Reset bias resistor · Adafruit Py Portal Pynt

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0217 · 9c8c5a

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_adafruit_adafruit_py_portal_pcb_adafruit_py_portal_pynt_current/README.md) · [Board pattern](../../../board_pattern_display_controller/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_py_portal_pcb_adafruit_py_portal_pynt_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R15 | 10K | 1 → ESP_RESET, 2 → GND | Reset connected to GND | [B55](../../../functional_block_programming_reset_bias/example/example_0044/README.md) |
| R6 | 10K | 1 → 3.3V, 2 → ~{RESET} | Reset connected to 3.3V | [B56](../../../functional_block_programming_reset_bias/example/example_0045/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
