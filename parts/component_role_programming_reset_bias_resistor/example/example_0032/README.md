<!-- atlas-category:start -->
# Reset bias resistor · Adafruit WINC1500 Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0032 · 16be4b

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_adafruit_adafruit_atwinc1500_wi_fi_breakout_pcb_adafruit_winc1500_breakout_current/README.md) · [Board pattern](../../../board_pattern_interface_wifi/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_atwinc1500_wi_fi_breakout_pcb_adafruit_winc1500_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 100K | 1 → GND, 2 → RST_5V | Reset connected to GND | [B3](../../../functional_block_analog_rail_bias/example/example_0067/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
