<!-- atlas-category:start -->
# LED current-limiting resistor · Spark Fun XRP Controller

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0809 · f97338

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_xrp_controller_spark_fun_xrp_controller_current/README.md) · [Board pattern](../../../board_pattern_controller_robotics/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_xrp_controller_spark_fun_xrp_controller_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R10 | 2.2k | 1 → Net-(D1-A), 2 → RADIO_GPIO0/LED | Only D1 and R10 share Net-(D1-A) | [B7](../../../functional_block_indicator_activity/example/example_0954/README.md) |
| R11 | 4.7k | 1 → Net-(D2-A), 2 → 3.3V | Only D2 and R11 share Net-(D2-A) | [B8](../../../functional_block_indicator_status_power/example/example_0363/README.md) |
| R12 | 10k | 1 → Net-(D3-A), 2 → 5V | Only D3 and R12 share Net-(D3-A) | [B9](../../../functional_block_indicator_status_power/example/example_0364/README.md) |
| R47 | 4.7k | 1 → Net-(D6-A), 2 → VIN | Only D6 and R47 share Net-(D6-A) | [B10](../../../functional_block_indicator_activity/example/example_0955/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
