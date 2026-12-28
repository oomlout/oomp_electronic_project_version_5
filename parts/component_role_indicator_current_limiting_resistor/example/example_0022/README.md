<!-- atlas-category:start -->
# LED current-limiting resistor · Micro Mod Datalogging Carrier Board

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0022 · 0833c8

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_data_logging_carrier_micro_mod_datalogging_carrier_board_current/README.md) · [Board pattern](../../../board_pattern_carrier_micromod/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_data_logging_carrier_micro_mod_datalogging_carrier_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R7 | 1k | 1 → CHG_LED, 2 → N$4 | Only D2 and R7 share N$4 | [B5](../../../functional_block_indicator_activity/example/example_0364/README.md) |
| R11 | 1k | 1 → N$5, 2 → N$6 | Only D5 and R11 share N$5 | [B4](../../../functional_block_indicator_status_power/example/example_0161/README.md) |
| R12 | 4.7k | 1 → N$9, 2 → N$8 | Only D7 and R12 share N$9 | [B6](../../../functional_block_indicator_status_power/example/example_0162/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
