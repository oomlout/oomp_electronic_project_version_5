<!-- atlas-category:start -->
# Reset bias resistor · Adafruit Feather M0 Wi Fi

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0099 · 48b7ab

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_adafruit_adafruit_feather_m0_wi_fi_winc1500_pcb_adafruit_feather_m0_wi_fi_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_samd/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_feather_m0_wi_fi_winc1500_pcb_adafruit_feather_m0_wi_fi_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R4 | 100k | 1 → D4_WINC_RST, 2 → GND | Reset connected to GND | [B13](../../../functional_block_configuration_pulldown/example/example_0003/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
