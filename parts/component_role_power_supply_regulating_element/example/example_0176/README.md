<!-- atlas-category:start -->
# Regulating element · Adafruit TPS62827 3.3 V Buck Converter

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0176 · 35ae98

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_adafruit_tps62827_pcb_tps62827_3_3_v_buck_converter_current/README.md) · [Board pattern](../../../board_pattern_power_converter/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_tps62827_pcb_tps62827_3_3_v_buck_converter_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC2 | TPS6282X | P$1 → EN, P$2 → Net-(IC2-PGOOD), P$3 → FB, P$4 → GND, P$5 → Net-(IC2-SW), P$6 → VIN | Primary device in power supply/switching converter/buck/tps6282x | [B2](../../../functional_block_power_supply_switching_converter_buck_tps6282x/example/example_0001/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
