<!-- atlas-category:start -->
# Reset bias resistor · Adafruit RP2040 CAN Bus Feather

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0006 · 02a790

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_adafruit_adafruit_rp2040_can_bus_feather_pcb_adafruit_rp2040_can_bus_feather_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_feather/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_rp2040_can_bus_feather_pcb_adafruit_rp2040_can_bus_feather_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 10K | 1 → +3V3, 2 → ~{RESET} | Reset connected to +3V3 | [B58](../../../functional_block_programming_reset_bias/example/example_0010/README.md) |
| R17 | 10K | 1 → CAN_RESET, 2 → +3V3 | Reset connected to +3V3 | [B59](../../../functional_block_programming_reset_bias/example/example_0003/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
