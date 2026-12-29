<!-- atlas-category:start -->
# Regulating element · Adafruit Bluefruit LE SPI Friend

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0611 · c0379f

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_adafruit_bluefruit_le_spi_friend_pcb_adafruit_bluefruit_le_spi_friend_current/README.md) · [Board pattern](../../../board_pattern_radio_bluetooth/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_bluefruit_le_spi_friend_pcb_adafruit_bluefruit_le_spi_friend_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U2 | MIC5225-3.3 | 1 → VIN, 2 → GND, 3 → VIN, 5 → 3.3V | Primary device in power supply/linear regulator/mic5225 | [B4](../../../functional_block_power_supply_linear_regulator_mic5225/example/example_0023/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
