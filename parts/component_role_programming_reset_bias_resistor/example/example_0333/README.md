<!-- atlas-category:start -->
# Reset bias resistor · Gator rtc

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0333 · eb1a4c

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_gator_rtc_gator_rtc_current/README.md) · [Board pattern](../../../board_pattern_realtime_clock_i2c/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_gator_rtc_gator_rtc_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R10 | 10k | 1 → ~{RST}, 2 → V_BATT | Reset connected to V_BATT | [B6](../../../functional_block_analog_resistor/example/example_1298/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
