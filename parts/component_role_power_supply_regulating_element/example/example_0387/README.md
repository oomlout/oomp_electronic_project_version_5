<!-- atlas-category:start -->
# Regulating element · Adafruit 2.7in Sharp Memory Display

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0387 · 7b6d64

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_adafruit_sharp_memory_display_pcbs_adafruit_2_7in_sharp_memory_display_current/README.md) · [Board pattern](../../../board_pattern_display_memory_lcd/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_sharp_memory_display_pcbs_adafruit_2_7in_sharp_memory_display_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC2 | AP3602 | 1 → 5.0V, 2 → GND, 3 → VIN, 4 → Net-(IC2-C-), 5 → VIN, 6 → Net-(IC2-C+) | Primary device in power supply/charge pump | [B2](../../../functional_block_power_supply_charge_pump/example/example_0009/README.md) |
| U2 | AP2112K-3.3 | 1 → VIN, 2 → GND, 3 → VIN, 5 → 3.3V | Primary device in power supply/linear regulator/ap2112k | [B4](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0034/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
