<!-- atlas-category:start -->
# Output bypass capacitor · PMS7003 Adapter

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0114 · 2e25e9

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_soldered_electronics_pms7003_sensor_adapter_hardware_design_sensor_pms7003_adapter_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_particulate_matter/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_soldered_electronics_pms7003_sensor_adapter_hardware_design_sensor_pms7003_adapter_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | CL10A226MPCNUBE | 1 → GND, 2 → 5V | Recorded association with U1 at VOUT on 5V | [B1](../../../functional_block_power_supply_switching_converter_tps613222/example/example_0001/README.md) |
| C2 | CL10A226MPCNUBE | 1 → GND, 2 → 5V | Recorded association with U1 at VOUT on 5V | [B1](../../../functional_block_power_supply_switching_converter_tps613222/example/example_0001/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
