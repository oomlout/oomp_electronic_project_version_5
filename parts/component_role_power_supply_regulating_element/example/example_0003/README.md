<!-- atlas-category:start -->
# Regulating element · Adafruit LM3671 Buck

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0003 · 006fa0

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_adafruit_lm3671_buck_converter_pcb_adafruit_lm3671_buck_current/README.md) · [Board pattern](../../../board_pattern_power_converter_buck/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_lm3671_buck_converter_pcb_adafruit_lm3671_buck_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | LM3671MF-3.3/NOPB | 1 → VIN, 2 → GND, 3 → EN, 4 → 3.3V, 5 → Net-(U1-SW) | Primary device in power supply/switching converter/buck/lm3671 | [B1](../../../functional_block_power_supply_switching_converter_buck_lm3671/example/example_0001/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
