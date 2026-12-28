<!-- atlas-category:start -->
# Regulating element · Adafruit TPS65131 Split Power Supply

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0728 · e3d0a2

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_adafruit_tps65131_split_power_supply_pcb_adafruit_tps65131_split_power_supply_current/README.md) · [Board pattern](../../../board_pattern_power_converter_split_rail/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_tps65131_split_power_supply_pcb_adafruit_tps65131_split_power_supply_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | TPS65131 | 1 → INP, 2 → GND, 3 → GND, 4 → VIN, 5 → VDD, 6 → VDD, 7 → BSW, 8 → ENABLE, 9 → GND, 10 → ENABLE, 11 → GND, 13 → OUTN, 14 → OUTN, 15 → -12V, 16 → FBN, 17 → VREF, 18 → Net-(U1-CN), 19 → GND, 21 → Net-(U1-CP), 22 → FBP, 23 → +12V, 24 → INP, 25 → GND | Primary device in power supply/switching converter/split rail/tps65131 | [B1](../../../functional_block_power_supply_switching_converter_split_rail_tps65131/example/example_0001/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
