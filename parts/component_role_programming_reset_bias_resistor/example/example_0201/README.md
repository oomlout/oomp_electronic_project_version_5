<!-- atlas-category:start -->
# Reset bias resistor · Adafruit Feather 32u4 FONA

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0201 · 8b2f51

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_adafruit_adafruit_feather_32u4_fona_pcb_adafruit_feather_32u4_fona_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_feather/example/example_0013/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_feather_32u4_fona_pcb_adafruit_feather_32u4_fona_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R9 | DNP | 1 → GND, 2 → 4_RST | Reset connected to GND | [B18](../../../functional_block_analog_rail_bias/example/example_0391/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
