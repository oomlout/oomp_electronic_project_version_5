<!-- atlas-category:start -->
# Output bypass capacitor · Adafruit ESP32 S3 8 MB No PSRAM

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0373 · 9b9739

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_adafruit_feather_esp32_s3_pcb_adafruit_esp32_s3_8_mb_no_psram_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_feather/example/example_0015/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_feather_esp32_s3_pcb_adafruit_esp32_s3_8_mb_no_psram_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at OUT on 3.3V | [B7](../../../functional_block_power_supply_linear_regulator/example/example_0013/README.md) |
| C2 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at OUT on 3.3V | [B7](../../../functional_block_power_supply_linear_regulator/example/example_0013/README.md) |
| C8 | 10µF | 1 → 3.3V, 2 → GND | Recorded association with U2 at OUT on 3.3V | [B7](../../../functional_block_power_supply_linear_regulator/example/example_0013/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
