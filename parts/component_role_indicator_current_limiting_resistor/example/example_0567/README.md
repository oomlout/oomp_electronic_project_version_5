<!-- atlas-category:start -->
# LED current-limiting resistor · Qwiic RTC RV8803

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0567 · ae8db1

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_real_time_clock_module_rv_8803_qwiic_rtc_rv8803_current/README.md) · [Board pattern](../../../board_pattern_realtime_clock_i2c/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_real_time_clock_module_rv_8803_qwiic_rtc_rv8803_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R3 | 1k | 1 → Net-(D2-PadA), 2 → Net-(LED0-Pad1) | Only D2 and R3 share Net-(D2-PadA) | [B4](../../../functional_block_indicator_status_power/example/example_0303/README.md) |
| R3 | 1k | 1 → Net-(D2-PadA), 2 → Net-(LED0-Pad1) | Only LED0 and R3 share Net-(LED0-Pad1) | [B4](../../../functional_block_indicator_status_power/example/example_0303/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
