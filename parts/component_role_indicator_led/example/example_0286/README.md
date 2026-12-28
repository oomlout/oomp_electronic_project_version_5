<!-- atlas-category:start -->
# Indicator LED · Sat Uplink

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0286 · 501c71

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_run_spot_run_sat_uplink_current/README.md) · [Board pattern](../../../board_pattern_host_shield_arduino_satellite/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_run_spot_run_sat_uplink_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| LED1 | Red | A → Net-(LED1-PadA), C → GND | Two-terminal LED in an indicator circuit | [B6](../../../functional_block_indicator_status_power/example/example_0218/README.md) |
| LED2 | Blue | A → Net-(LED2-PadA), C → GND | Two-terminal LED in an indicator circuit | [B4](../../../functional_block_indicator_activity/example/example_0533/README.md) |
| LED3 | Green | A → Net-(LED3-PadA), C → GND | Two-terminal LED in an indicator circuit | [B5](../../../functional_block_indicator_activity/example/example_0534/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
