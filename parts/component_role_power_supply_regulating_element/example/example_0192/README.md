<!-- atlas-category:start -->
# Regulating element · Lilypad Arduino USB

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0192 · 3b730e

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_lily_pad_arduino_usb_lilypad_arduino_usb_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_wearable/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_lily_pad_arduino_usb_lilypad_arduino_usb_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U2 | MIC5219 | 1 → 5V, 2 → GND, 3 → Net-(U2-EN), 4 → Net-(U2-BP), 5 → 3.3V | Primary device in power supply/linear regulator/mic5219 | [B9](../../../functional_block_power_supply_linear_regulator_mic5219/example/example_0003/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
