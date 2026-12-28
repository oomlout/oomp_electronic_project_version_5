<!-- atlas-category:start -->
# LED current-limiting resistor · SMT Datalogger Shield Rev B

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0104 · 20dabe

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_adafruit_data_logger_shield_smt_datalogger_shield_rev_b_current/README.md) · [Board pattern](../../../board_pattern_data_logger_rtc/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_data_logger_shield_smt_datalogger_shield_rev_b_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R4 | 1k | 1 → Net-(JP2-Pad1), 2 → Net-(LED1-PadA) | Only LED1 and R4 share Net-(LED1-PadA) | [B4](../../../functional_block_indicator_activity/example/example_0040/README.md) |
| R3 | 1k | 1 → Net-(LED2-PadA), 2 → Net-(JP2-Pad2) | Only LED2 and R3 share Net-(LED2-PadA) | [B2](../../../functional_block_indicator_activity/example/example_0039/README.md) |
| R6 | 1k | 1 → Net-(LED3-PadA), 2 → SCK | Only LED3 and R6 share Net-(LED3-PadA) | [B5](../../../functional_block_indicator_activity/example/example_0041/README.md) |
| R7 | 1k | 1 → Net-(LED4-PadA), 2 → +3V3 | Only LED4 and R7 share Net-(LED4-PadA) | [B3](../../../functional_block_indicator_status_power/example/example_0017/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
