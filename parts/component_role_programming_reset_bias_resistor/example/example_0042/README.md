<!-- atlas-category:start -->
# Reset bias resistor · Adafruit Itsy Bitsy RP2040

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0042 · 1f2a53

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_adafruit_adafruit_itsy_bitsy_rp2040_pcb_adafruit_itsy_bitsy_rp2040_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_rp2040/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_itsy_bitsy_rp2040_pcb_adafruit_itsy_bitsy_rp2040_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R5 | 10K | 1 → +3V3, 2 → ~{RESET} | Reset connected to +3V3 | [B21](../../../functional_block_programming_reset_bias/example/example_0011/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
