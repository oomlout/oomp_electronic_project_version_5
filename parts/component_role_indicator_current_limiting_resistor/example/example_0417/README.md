<!-- atlas-category:start -->
# LED current-limiting resistor · Spark Fun Lo Ra Serial 868 MHz 1 W

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0417 · 81c270

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_lo_ra_serial_spark_fun_lo_ra_serial_868_mhz_1_w_current/README.md) · [Board pattern](../../../board_pattern_radio_serial/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_lo_ra_serial_spark_fun_lo_ra_serial_868_mhz_1_w_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R20 | 22Ω | 1 → Net-(Q3-C), 2 → Net-(D1-PadC) | Only D1 and R20 share Net-(D1-PadC) | [B7](../../../functional_block_indicator_activity/example/example_0667/README.md) |
| R5 | 0 | 1 → GND, 2 → Net-(D2-PadC) | Only D2 and R5 share Net-(D2-PadC) | [B6](../../../functional_block_indicator_activity/example/example_0664/README.md) |
| R12 | 330 | 1 → GND, 2 → Net-(D3-PadC) | Only D3 and R12 share Net-(D3-PadC) | [B12](../../../functional_block_indicator_activity/example/example_0666/README.md) |
| R9 | 22Ω | 1 → Net-(Q4-C), 2 → Net-(D4-PadC) | Only D4 and R9 share Net-(D4-PadC) | [B8](../../../functional_block_indicator_activity/example/example_0668/README.md) |
| R1 | 1k | 1 → GND, 2 → Net-(D5-PadC) | Only D5 and R1 share Net-(D5-PadC) | [B11](../../../functional_block_indicator_status_power/example/example_0268/README.md) |
| R21 | 22Ω | 1 → Net-(Q5-C), 2 → Net-(D7-PadC) | Only D7 and R21 share Net-(D7-PadC) | [B9](../../../functional_block_indicator_activity/example/example_0669/README.md) |
| R22 | 22Ω | 1 → Net-(Q6-C), 2 → Net-(D8-PadC) | Only D8 and R22 share Net-(D8-PadC) | [B10](../../../functional_block_indicator_activity/example/example_0665/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
