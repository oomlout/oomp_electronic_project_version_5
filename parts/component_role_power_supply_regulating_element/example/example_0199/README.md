<!-- atlas-category:start -->
# Regulating element · Adafruit ESP32 S3 TFT Feather

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0199 · 3e8138

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_adafruit_esp32_s3_tft_feather_pcb_adafruit_esp32_s3_tft_feather_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_feather/example/example_0009/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_esp32_s3_tft_feather_pcb_adafruit_esp32_s3_tft_feather_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U2 | AP2112-3.3 | 1 → VHI, 2 → GND, 3 → EN, 5 → 3.3V | Primary device in power supply/linear regulator/ap2112 | [B9](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0012/README.md) |
| U5 | AP2112-3.3 | 1 → VHI, 2 → GND, 3 → I2C_PWR, 5 → VSENSOR | Primary device in power supply/linear regulator/ap2112 | [B10](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0013/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
