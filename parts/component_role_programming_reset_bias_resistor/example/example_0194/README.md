<!-- atlas-category:start -->
# Reset bias resistor · Adafruit MEMENTO Camera Board

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0194 · 85c8a3

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_adafruit_adafruit_memento_pcb_adafruit_memento_camera_board_current/README.md) · [Board pattern](../../../board_pattern_camera_digital/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_memento_pcb_adafruit_memento_camera_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 10K | 1 → RESET, 2 → 3.3V | Reset connected to 3.3V | [B108](../../../functional_block_programming_reset_bias/example/example_0048/README.md) |
| R27 | 47K | 1 → CAM_RST, 2 → GND | Reset connected to GND | [B44](../../../functional_block_analog_rail_bias/example/example_0369/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
