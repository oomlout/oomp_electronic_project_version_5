<!-- atlas-category:start -->
# LED current-limiting resistor · ESP32S3

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0583 · b2b6b3

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_hanqaqa_easyduino_esp32s3_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp32/example/example_0010/README.md) · [Source pins and placement](../../../oomp_project_github_hanqaqa_easyduino_esp32s3_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R6 | 5.1k | 1 → Net-(D1-A), 2 → VBUS | Only D1 and R6 share Net-(D1-A) | [B3](../../../functional_block_indicator_status_power/example/example_0144/README.md) |
| R9 | 2.4k | 1 → Net-(D4-A), 2 → /GPIO38 | Only D4 and R9 share Net-(D4-A) | [B4](../../../functional_block_indicator_activity/example/example_0349/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
