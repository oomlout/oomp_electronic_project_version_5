<!-- atlas-category:start -->
# LED current-limiting resistor · Adafruit GPS Logger Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0537 · a605ed

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_adafruit_adafruit_gps_logger_shield_pcb_adafruit_gps_logger_shield_current/README.md) · [Board pattern](../../../board_pattern_data_logger_gps/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_gps_logger_shield_pcb_adafruit_gps_logger_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 1K | 1 → GND, 2 → N$2 | Only LED1 and R1 share N$2 | [B2](../../../functional_block_indicator_activity/example/example_0229/README.md) |
| R9 | 1k | 1 → N$8, 2 → SCK | Only LED4 and R9 share N$8 | [B3](../../../functional_block_indicator_activity/example/example_0230/README.md) |
| R10 | 1k | 1 → N$150, 2 → 3.3V | Only LED5 and R10 share N$150 | [B1](../../../functional_block_indicator_status_power/example/example_0082/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
