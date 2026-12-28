<!-- atlas-category:start -->
# LED current-limiting resistor · Spark Fun GPS RTK Surveyor

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0460 · 8f7450

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_rtk_surveyor_spark_fun_gps_rtk_surveyor_current/README.md) · [Board pattern](../../../board_pattern_gnss_rtk/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_rtk_surveyor_spark_fun_gps_rtk_surveyor_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R11 | 20 | 1 → Net-(D1-PadA), 2 → ZED_PPS_STAT | Only D1 and R11 share Net-(D1-PadA) | [B14](../../../functional_block_indicator_activity/example/example_0699/README.md) |
| R25 | 20 | 1 → ESP_15/LED_10CM, 2 → Net-(D10-PadA) | Only D10 and R25 share Net-(D10-PadA) | [B9](../../../functional_block_indicator_activity/example/example_0700/README.md) |
| R26 | 20 | 1 → ESP_2/LED_1CM, 2 → Net-(D11-PadA) | Only D11 and R26 share Net-(D11-PadA) | [B10](../../../functional_block_indicator_activity/example/example_0695/README.md) |
| R34 | 330 | 1 → ESP_4/LED_BASE_STAT, 2 → Net-(D12-PadA) | Only D12 and R34 share Net-(D12-PadA) | [B12](../../../functional_block_indicator_activity/example/example_0697/README.md) |
| R12 | 330 | 1 → Net-(D3-PadA), 2 → 3.3V | Only D3 and R12 share Net-(D3-PadA) | [B13](../../../functional_block_indicator_activity/example/example_0698/README.md) |
| R10 | 330 | 1 → ESP_12/LED_BLUETOOTH, 2 → Net-(D4-PadA) | Only D4 and R10 share Net-(D4-PadA) | [B8](../../../functional_block_indicator_activity/example/example_0694/README.md) |
| R24 | 20 | 1 → ESP_13/LED_100CM, 2 → Net-(D8-PadA) | Only D8 and R24 share Net-(D8-PadA) | [B11](../../../functional_block_indicator_activity/example/example_0696/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
