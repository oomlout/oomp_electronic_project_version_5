<!-- atlas-category:start -->
# Indicator LED · Dual Port Logging Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0911 · fb2b56

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_thing_plus_dual_port_logging_shield_dual_port_logging_shield_current/README.md) · [Board pattern](../../../board_pattern_shield_data_logger/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_thing_plus_dual_port_logging_shield_dual_port_logging_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D1 | RED | A → Net-(D1-PadA), C → Net-(D1-PadC) | Two-terminal LED in an indicator circuit | [B4](../../../functional_block_indicator_status_power/example/example_0366/README.md) |
| D2 | Yellow | A → Net-(D2-PadA), C → Net-(D2-PadC) | Two-terminal LED in an indicator circuit | [B5](../../../functional_block_indicator_activity/example/example_0960/README.md) |
| LED1 | JUMPER-SMT_2_NC_TRACE_SILK | 1 → GND, 2 → Net-(D1-PadC) | Two-terminal LED in an indicator circuit | [B4](../../../functional_block_indicator_status_power/example/example_0366/README.md) |
| LED2 | JUMPER-SMT_2_NC_TRACE_SILK | 1 → GND, 2 → Net-(D2-PadC) | Two-terminal LED in an indicator circuit | [B5](../../../functional_block_indicator_activity/example/example_0960/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
