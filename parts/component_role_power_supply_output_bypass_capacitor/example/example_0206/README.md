<!-- atlas-category:start -->
# Output bypass capacitor · Sat Uplink

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0206 · 501c71

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_run_spot_run_sat_uplink_current/README.md) · [Board pattern](../../../board_pattern_host_shield_arduino_satellite/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_run_spot_run_sat_uplink_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C5 | 1uF | 1 → 3V-GPS, 2 → GND | Recorded association with U6 at OUT on 3V-GPS | [B1](../../../functional_block_power_supply_linear_regulator_mic521930/example/example_0001/README.md) |
| C6 | 10uF | A → 3V-GPS, C → GND | Recorded association with U6 at OUT on 3V-GPS | [B1](../../../functional_block_power_supply_linear_regulator_mic521930/example/example_0001/README.md) |
| C7 | 0.1uF | 1 → GND, 2 → 3V-GPS | Recorded association with U6 at OUT on 3V-GPS | [B1](../../../functional_block_power_supply_linear_regulator_mic521930/example/example_0001/README.md) |
| C13 | 1uF | 1 → 3V-PIC, 2 → GND | Recorded association with U7 at OUT on 3V-PIC | [B2](../../../functional_block_power_supply_linear_regulator_mic521930/example/example_0002/README.md) |
| C14 | 10uF | A → 3V-PIC, C → GND | Recorded association with U7 at OUT on 3V-PIC | [B2](../../../functional_block_power_supply_linear_regulator_mic521930/example/example_0002/README.md) |
| C15 | 0.1uF | 1 → GND, 2 → 3V-PIC | Recorded association with U7 at OUT on 3V-PIC | [B2](../../../functional_block_power_supply_linear_regulator_mic521930/example/example_0002/README.md) |
| C10 | 0.1uF | 1 → GND, 2 → 1.8V-GPS | Recorded association with U2 at OUT on 1.8V-GPS | [B3](../../../functional_block_power_supply_linear_regulator_ap7311/example/example_0001/README.md) |
| C12 | 10uF | A → 1.8V-GPS, C → GND | Recorded association with U2 at OUT on 1.8V-GPS | [B3](../../../functional_block_power_supply_linear_regulator_ap7311/example/example_0001/README.md) |
| C8 | 1uF | 1 → 1.8V-GPS, 2 → GND | Recorded association with U2 at OUT on 1.8V-GPS | [B3](../../../functional_block_power_supply_linear_regulator_ap7311/example/example_0001/README.md) |
| C2 | 10uF | A → 3.3V, C → GND | Recorded association with U1 at OUT on 3.3V | [B7](../../../functional_block_power_supply_linear_regulator_mic521933/example/example_0001/README.md) |
| C3 | 1uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at OUT on 3.3V | [B7](../../../functional_block_power_supply_linear_regulator_mic521933/example/example_0001/README.md) |
| C4 | 0.1uF | 1 → GND, 2 → 3.3V | Recorded association with U1 at OUT on 3.3V | [B7](../../../functional_block_power_supply_linear_regulator_mic521933/example/example_0001/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
