<!-- atlas-category:start -->
# Output bypass capacitor · Adafruit MPM3610

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0111 · 2ba6f5

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_adafruit_mpm3610_pcb_adafruit_mpm3610_current/README.md) · [Board pattern](../../../board_pattern_power_converter_buck/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_mpm3610_pcb_adafruit_mpm3610_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 22uF | 1 → 3.3V, 2 → GND | Recorded association with IC1 at OUT on 3.3V | [B1](../../../functional_block_power_supply_switching_converter_buck_mpm3610/example/example_0001/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
