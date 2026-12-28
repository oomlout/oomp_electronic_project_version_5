<!-- atlas-category:start -->
# Reset bias resistor · Adafruit Bluefruit LE Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0174 · 7705ad

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_adafruit_adafruit_bluefruit_le_shield_pcb_adafruit_bluefruit_le_shield_current/README.md) · [Board pattern](../../../board_pattern_radio_shield_spi/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_bluefruit_le_shield_pcb_adafruit_bluefruit_le_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R3 | 100K | 1 → +5V, 2 → BLE_RST | Reset connected to +5V | [B1](../../../functional_block_level_translation_bus_channel/example/example_0001/README.md) |
| R4 | 100K | 1 → 3.3V, 2 → SWDIO/RST | Reset connected to 3.3V | [B1](../../../functional_block_level_translation_bus_channel/example/example_0001/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
