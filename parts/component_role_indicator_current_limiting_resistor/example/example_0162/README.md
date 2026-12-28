<!-- atlas-category:start -->
# LED current-limiting resistor · Qwiic Pocket Dev ESP32 C6

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0162 · 341865

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_qwiic_pocket_dev_board_esp32_c6_qwiic_pocket_dev_esp32_c6_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_wifi/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_qwiic_pocket_dev_board_esp32_c6_qwiic_pocket_dev_esp32_c6_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 4.7k | 1 → GND, 2 → Net-(D1-PadC) | Only D1 and R1 share Net-(D1-PadC) | [B11](../../../functional_block_indicator_status_power/example/example_0197/README.md) |
| R2 | 2.2k | 1 → GND, 2 → Net-(D2-PadC) | Only D2 and R2 share Net-(D2-PadC) | [B10](../../../functional_block_indicator_activity/example/example_0467/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
