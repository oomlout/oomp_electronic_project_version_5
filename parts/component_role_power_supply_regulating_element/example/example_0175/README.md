<!-- atlas-category:start -->
# Regulating element · Adafruit Feather RP2040 USB Host

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0175 · 358d68

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_adafruit_feather_rp2040_usb_host_pcb_adafruit_feather_rp2040_usb_host_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_feather_rp2040_usb_host_pcb_adafruit_feather_rp2040_usb_host_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC2 | TPS61023 | 1 → FB, 2 → 5V_EN, 3 → VHI, 4 → GND, 5 → SW, 6 → 5.0V | Primary device in power supply/switching converter/boost/tps61023 | [B6](../../../functional_block_power_supply_switching_converter_boost_tps61023/example/example_0001/README.md) |
| U2 | RT9080-3.3 | 1 → VHI, 2 → GND, 3 → EN, 5 → +3V3 | Primary device in power supply/linear regulator/rt9080 | [B13](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0008/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
