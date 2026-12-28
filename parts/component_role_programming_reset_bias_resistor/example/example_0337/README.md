<!-- atlas-category:start -->
# Reset bias resistor · Adafruit Radio Feather Wing

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0337 · efe402

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_adafruit_adafruit_radio_feather_wing_pcb_adafruit_radio_feather_wing_current/README.md) · [Board pattern](../../../board_pattern_radio_shield_spi/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_radio_feather_wing_pcb_adafruit_radio_feather_wing_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 100k | 1 → RST, 2 → 3.3V | Reset connected to 3.3V | [B2](../../../functional_block_analog_rail_bias/example/example_0658/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
