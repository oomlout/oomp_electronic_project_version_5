<!-- atlas-category:start -->
# Regulating element · Adafruit ESP32 S3rse TFT Feather

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0052 · 11d49f

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_adafruit_esp32_s3_reverse_tft_feather_pcb_adafruit_esp32_s3rse_tft_feather_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_feather/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_esp32_s3_reverse_tft_feather_pcb_adafruit_esp32_s3rse_tft_feather_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U2 | RT9080/AP2112-3.3 | 1 → VHI, 2 → GND, 3 → EN, 5 → 3.3V | Primary device in power supply/linear regulator | [B9](../../../functional_block_power_supply_linear_regulator/example/example_0002/README.md) |
| U5 | RT9080/AP2112-3.3 | 1 → VHI, 2 → GND, 3 → I2CTFT_POWER, 5 → VSENSOR | Primary device in power supply/linear regulator | [B10](../../../functional_block_power_supply_linear_regulator/example/example_0003/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
