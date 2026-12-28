<!-- atlas-category:start -->
# Output bypass capacitor · Spark Fun ESP8266 Wi Fi Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0055 · 14ee5a

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_esp8266_wi_fi_shield_spark_fun_esp8266_wi_fi_shield_current/README.md) · [Board pattern](../../../board_pattern_radio_shield_uart/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_esp8266_wi_fi_shield_spark_fun_esp8266_wi_fi_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C6 | 2.2uF | 1 → VCC, 2 → GND | Recorded association with U1 at OUT on VCC | [B6](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0080/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
