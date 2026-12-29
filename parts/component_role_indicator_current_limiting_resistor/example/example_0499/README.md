<!-- atlas-category:start -->
# LED current-limiting resistor · Spark Fun Pi AVR Programmer HAT

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0499 · 9abf7d

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_pi_avr_programmer_hat_spark_fun_pi_avr_programmer_hat_current/README.md) · [Board pattern](../../../board_pattern_programming_isp/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_pi_avr_programmer_hat_spark_fun_pi_avr_programmer_hat_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 1K | 1 → Net-(D1-PadA), 2 → 3.3V | Only D1 and R1 share Net-(D1-PadA) | [B6](../../../functional_block_indicator_status_power/example/example_0288/README.md) |
| R20 | 1K | 1 → Net-(D10-PadA), 2 → SERIAL_UPLOAD_FAIL | Only D10 and R20 share Net-(D10-PadA) | [B12](../../../functional_block_indicator_activity/example/example_0739/README.md) |
| R2 | 1K | 1 → Net-(D2-PadA), 2 → FLASH_HEX_FAIL | Only D2 and R2 share Net-(D2-PadA) | [B13](../../../functional_block_indicator_activity/example/example_0740/README.md) |
| R3 | 1K | 1 → Net-(D3-PadA), 2 → FUSE_BITS_FAIL | Only D3 and R3 share Net-(D3-PadA) | [B14](../../../functional_block_indicator_activity/example/example_0741/README.md) |
| R4 | 1K | 1 → Net-(D4-PadA), 2 → FUSE_BITS_PASS | Only D4 and R4 share Net-(D4-PadA) | [B7](../../../functional_block_indicator_activity/example/example_0736/README.md) |
| R5 | 1K | 1 → Net-(D5-PadA), 2 → SCRIPT | Only D5 and R5 share Net-(D5-PadA) | [B8](../../../functional_block_indicator_activity/example/example_0743/README.md) |
| R6 | 1K | 1 → Net-(D6-PadA), 2 → FLASH_HEX_PASS | Only D6 and R6 share Net-(D6-PadA) | [B9](../../../functional_block_indicator_activity/example/example_0744/README.md) |
| R8 | 1K | 1 → Net-(D7-PadA), 2 → LOCK_BITS_PASS | Only D7 and R8 share Net-(D7-PadA) | [B10](../../../functional_block_indicator_activity/example/example_0737/README.md) |
| R9 | 1K | 1 → Net-(D8-PadA), 2 → LOCK_BITS_FAIL | Only D8 and R9 share Net-(D8-PadA) | [B15](../../../functional_block_indicator_activity/example/example_0742/README.md) |
| R19 | 1K | 1 → Net-(D9-PadA), 2 → SERIAL_UPLOAD_PASS | Only D9 and R19 share Net-(D9-PadA) | [B11](../../../functional_block_indicator_activity/example/example_0738/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
