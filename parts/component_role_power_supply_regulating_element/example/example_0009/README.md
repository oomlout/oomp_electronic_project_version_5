<!-- atlas-category:start -->
# Regulating element · Adafruit RP2040 CAN Bus Feather

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0009 · 02a790

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_adafruit_rp2040_can_bus_feather_pcb_adafruit_rp2040_can_bus_feather_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_feather/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_rp2040_can_bus_feather_pcb_adafruit_rp2040_can_bus_feather_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U2 | RT9080-3.3 | 1 → VHI, 2 → GND, 3 → EN, 5 → +3V3 | Primary device in power supply/linear regulator/rt9080 | [B6](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0008/README.md) |
| U4 | AP3602 | 1 → 5.0V, 2 → GND, 3 → 5V_SHDN, 4 → Net-(U4-C-), 5 → +3V3, 6 → Net-(U4-C+) | Primary device in power supply/charge pump | [B57](../../../functional_block_power_supply_charge_pump/example/example_0001/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
