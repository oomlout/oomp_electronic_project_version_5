<!-- atlas-category:start -->
# Output bypass capacitor · Adafruit Feather RP2040 Prop Maker

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0585 · ef9673

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_adafruit_rp2040_prop_maker_feather_pcb_adafruit_feather_rp2040_prop_maker_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_feather/example/example_0020/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_rp2040_prop_maker_feather_pcb_adafruit_feather_rp2040_prop_maker_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C15 | 1uF/25V | 1 → +3V3, 2 → GND | Recorded association with U2 at OUT on +3V3 | [B8](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0008/README.md) |
| C4 | 10uF/16V | 1 → +3V3, 2 → GND | Recorded association with U2 at OUT on +3V3 | [B8](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0008/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
