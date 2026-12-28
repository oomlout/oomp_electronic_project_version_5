<!-- atlas-category:start -->
# Regulating element · IOIO OTG

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0066 · 149812

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_ioio_otg_ioio_otg_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_pic24/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_ioio_otg_ioio_otg_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U2 | TPS62133RGTT | 1 → Net-(L2-1), 2 → Net-(L2-1), 3 → Net-(L2-1), 5 → GND, 6 → GND, 7 → GND, 8 → GND, 9 → Net-(U2-SS_TR), 10 → VIN, 11 → VIN, 12 → VIN, 13 → VIN, 14 → 5V, 15 → GND, 16 → GND, EXT → GND | Primary device in power supply/switching converter/tps62133 | [B42](../../../functional_block_power_supply_switching_converter_tps62133/example/example_0001/README.md) |
| U3 | MIC5216 | 1 → 5V, 2 → 5V, 3 → 3.3V, 5 → GND, 6 → GND, 7 → GND, 8 → GND | Primary device in power supply/linear regulator/mic5216 | [B4](../../../functional_block_power_supply_linear_regulator_mic5216/example/example_0001/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
