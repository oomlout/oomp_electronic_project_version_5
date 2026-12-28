<!-- atlas-category:start -->
# Regulating element · Adafruit Floppy Feather Wing

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0328 · 69c5d7

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_adafruit_floppy_feather_wing_pcb_adafruit_floppy_feather_wing_current/README.md) · [Board pattern](../../../board_pattern_storage_shield_floppy/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_floppy_feather_wing_pcb_adafruit_floppy_feather_wing_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | AP3602 | 1 → 5.0V, 2 → GND, 3 → 3.3V, 4 → Net-(IC1-C-), 5 → 3.3V, 6 → Net-(IC1-C+) | Primary device in power supply/charge pump | [B1](../../../functional_block_power_supply_charge_pump/example/example_0007/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
