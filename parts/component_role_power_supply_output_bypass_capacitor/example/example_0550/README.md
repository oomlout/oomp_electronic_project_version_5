<!-- atlas-category:start -->
# Output bypass capacitor · Adafruit HUZZAH32 ESP32 Feather

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0550 · e2d1f7

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_adafruit_huzzah32_esp32_feather_pcb_adafruit_huzzah32_esp32_feather_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp32/example/example_0012/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_huzzah32_esp32_feather_pcb_adafruit_huzzah32_esp32_feather_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at OUT on 3.3V | [B8](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0044/README.md) |
| C8 | 10µF | 1 → 3.3V, 2 → GND | Recorded association with U2 at OUT on 3.3V | [B8](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0044/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
