<!-- atlas-category:start -->
# Reset bias resistor · Adafruit Fruit Jam

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0041 · 1eab69

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_adafruit_adafruit_fruit_jam_pcb_adafruit_fruit_jam_current/README.md) · [Board pattern](../../../board_pattern_controller_computer/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_fruit_jam_pcb_adafruit_fruit_jam_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R13 | 10K | 1 → PERIPH_RST, 2 → 3.3V | Reset connected to 3.3V | [B25](../../../functional_block_analog_rail_bias/example/example_0089/README.md) |
| R21 | 10K | 1 → 3.3V, 2 → !RESET | Reset connected to 3.3V | [B118](../../../functional_block_programming_reset_bias/example/example_0009/README.md) |
| R7 | 10K | 1 → PERIPH_RST, 2 → 3.3V | Reset connected to 3.3V | [B30](../../../functional_block_analog_rail_bias/example/example_0094/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
