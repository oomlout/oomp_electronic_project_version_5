<!-- atlas-category:start -->
# LED current-limiting resistor · Micro Mod ATP Constellation

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0426 · 847aee

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_atp_carrier_board_promo_constellation_micro_mod_atp_constellation_current/README.md) · [Board pattern](../../../board_pattern_carrier_micromod/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_atp_carrier_board_promo_constellation_micro_mod_atp_constellation_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 1k | 1 → N$1, 2 → 3.3V | Only D2 and R1 share N$1 | [B4](../../../functional_block_indicator_status_power/example/example_0306/README.md) |
| R4 | 1k | 1 → N$2, 2 → VIN | Only D3 and R4 share N$2 | [B5](../../../functional_block_indicator_status_power/example/example_0307/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
