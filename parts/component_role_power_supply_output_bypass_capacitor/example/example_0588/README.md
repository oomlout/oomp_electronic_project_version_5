<!-- atlas-category:start -->
# Output bypass capacitor · Adafruit tfttouchshield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0588 · f142cf

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_adafruit_2_8_tft_shield_v2_pcb_adafruit_tfttouchshield_current/README.md) · [Board pattern](../../../board_pattern_display_shield_spi/example/example_0013/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_2_8_tft_shield_v2_pcb_adafruit_tfttouchshield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 10uF | 1 → VCC, 2 → GND | Inferred association with IC4 at VOUT on VCC | [B4](../../../functional_block_power_supply_linear_regulator_mic5225/example/example_0026/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
