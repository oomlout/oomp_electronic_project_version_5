<!-- atlas-category:start -->
# Regulating element · Adafruit Qualia S3 RGB666

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0492 · 9d26c0

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_adafruit_qualia_s3_rgb666_pcb_adafruit_qualia_s3_rgb666_current/README.md) · [Board pattern](../../../board_pattern_display_parallel/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_qualia_s3_rgb666_pcb_adafruit_qualia_s3_rgb666_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | TPS61169 | 1 → Net-(L1-2), 2 → GND, 3 → LEDK, 4 → BACKLIGHT, 5 → +5V | Primary device in power supply/switching converter/tps61169 | [B56](../../../functional_block_power_supply_switching_converter_tps61169/example/example_0002/README.md) |
| U2 | AP2112K-3.3 | 1 → +5V, 2 → GND, 3 → +5V, 5 → 3.3V | Primary device in power supply/linear regulator/ap2112k | [B5](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0045/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
