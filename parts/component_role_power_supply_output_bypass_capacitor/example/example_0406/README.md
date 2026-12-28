<!-- atlas-category:start -->
# Output bypass capacitor · Lily Pad USB Plus Standalone

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0406 · a8c1f3

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_lily_pad_usb_plus_standalone_lily_pad_usb_plus_standalone_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_usb/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_lily_pad_usb_plus_standalone_lily_pad_usb_plus_standalone_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C6 | 4.7uF | 1 → GND, 2 → 3.3V | Recorded association with U2 at OUT on 3.3V | [B12](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0125/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
