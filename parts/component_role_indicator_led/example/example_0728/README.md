<!-- atlas-category:start -->
# Indicator LED · F9 P Carrier Board

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0728 · c66d18

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_gnss_f9_p_carrier_board_f9_p_carrier_board_current/README.md) · [Board pattern](../../../board_pattern_adapter_carrier/example/example_0014/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_gnss_f9_p_carrier_board_f9_p_carrier_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D10 | BLUE | A → GEO_STAT, C → N$46 | Two-terminal LED in an indicator circuit | [B7](../../../functional_block_indicator_activity/example/example_0838/README.md) |
| D2 | RED | A → 3.3V, C → N$1 | Two-terminal LED in an indicator circuit | [B10](../../../functional_block_indicator_status_power/example/example_0320/README.md) |
| D3 | RED | A → VIN, C → N$4 | Two-terminal LED in an indicator circuit | [B11](../../../functional_block_indicator_status_power/example/example_0321/README.md) |
| D8 | BLUE | A → PPS, C → N$28 | Two-terminal LED in an indicator circuit | [B8](../../../functional_block_indicator_activity/example/example_0839/README.md) |
| D9 | BLUE | A → RTK_STAT, C → N$29 | Two-terminal LED in an indicator circuit | [B9](../../../functional_block_indicator_activity/example/example_0840/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
