<!-- atlas-category:start -->
# Reset bias resistor · ESP32

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0142 · 63cfd7

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_hanqaqa_easyduino_esp32_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0013/README.md) · [Source pins and placement](../../../oomp_project_github_hanqaqa_easyduino_esp32_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R8 | 5.1k | 1 → /~{RST}, 2 → VBUS | Reset connected to VBUS | [B10](../../../functional_block_analog_rail_bias/example/example_0758/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
