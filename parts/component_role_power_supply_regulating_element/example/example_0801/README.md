<!-- atlas-category:start -->
# Regulating element · Adafruit Pixel Shifter

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0801 · f8ff1a

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_adafruit_pixel_shifter_pcb_adafruit_pixel_shifter_current/README.md) · [Board pattern](../../../board_pattern_lighting_level_shifter/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_pixel_shifter_pcb_adafruit_pixel_shifter_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | AP3602 | 1 → 5.0V, 2 → GND, 3 → VIN, 4 → Net-(IC1-C-), 5 → VIN, 6 → Net-(IC1-C+) | Primary device in power supply/charge pump/ap3602 | [B1](../../../functional_block_power_supply_charge_pump_ap3602/example/example_0002/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
