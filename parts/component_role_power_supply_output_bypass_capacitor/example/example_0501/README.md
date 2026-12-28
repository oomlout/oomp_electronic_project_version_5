<!-- atlas-category:start -->
# Output bypass capacitor · Adafruit TPS61023

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0501 · ce0a69

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_adafruit_tps61023_pcb_adafruit_tps61023_current/README.md) · [Board pattern](../../../board_pattern_power_converter_boost/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_tps61023_pcb_adafruit_tps61023_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 22uF | 1 → VDD, 2 → GND | Recorded association with IC1 at VOUT on VDD | [B1](../../../functional_block_power_supply_switching_converter_boost_tps61023/example/example_0003/README.md) |
| C3 | 22uF | 1 → VDD, 2 → GND | Recorded association with IC1 at VOUT on VDD | [B1](../../../functional_block_power_supply_switching_converter_boost_tps61023/example/example_0003/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
