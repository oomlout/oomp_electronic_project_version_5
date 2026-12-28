<!-- atlas-category:start -->
# Output bypass capacitor · Adafruit Py Portal Pynt

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0374 · 9c8c5a

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_adafruit_py_portal_pcb_adafruit_py_portal_pynt_current/README.md) · [Board pattern](../../../board_pattern_display_controller/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_py_portal_pcb_adafruit_py_portal_pynt_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C11 | .1u | 1 → GND, 2 → 3.3V | Recorded association with U1 at OUT on 3.3V | [B8](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0030/README.md) |
| C13 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at OUT on 3.3V | [B8](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0030/README.md) |
| C3 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at OUT on 3.3V | [B8](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0030/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
