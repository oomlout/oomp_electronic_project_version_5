<!-- atlas-category:start -->
# Reset bias resistor · ESP32S3

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0261 · b2b6b3

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_hanqaqa_easyduino_esp32s3_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp32/example/example_0010/README.md) · [Source pins and placement](../../../oomp_project_github_hanqaqa_easyduino_esp32s3_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R11 | 5.1k | 1 → /~{RST}, 2 → VBUS | Reset connected to VBUS | [B15](../../../functional_block_analog_rail_bias/example/example_0758/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
