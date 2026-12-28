<!-- atlas-category:start -->
# LED current-limiting resistor · Qwiic GNSS SAM-M8Q

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0112 · 237f4c

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_qwiic_gnss_sam_m8_q_qwiic_gnss_sam_m8q_current/README.md) · [Board pattern](../../../board_pattern_gnss_usb/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_qwiic_gnss_sam_m8_q_qwiic_gnss_sam_m8q_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R3 | 4.7k | 1 → Net-(D1-A), 2 → Net-(JP1-A) | Only D1 and R3 share Net-(D1-A) | [B5](../../../functional_block_indicator_status_power/example/example_0213/README.md) |
| R5 | 2.2k | 1 → Net-(D2-A), 2 → Net-(JP3-A) | Only D2 and R5 share Net-(D2-A) | [B4](../../../functional_block_indicator_activity/example/example_0428/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
