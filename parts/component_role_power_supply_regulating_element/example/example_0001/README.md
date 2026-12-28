<!-- atlas-category:start -->
# Regulating element · Adafruit Metro RP2350

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0001 · 001761

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_adafruit_metro_rp2350_pcb_adafruit_metro_rp2350_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_metro_rp2350_pcb_adafruit_metro_rp2350_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | TPS563201 | 1 → GND, 2 → SW, 3 → VIN, 4 → Net-(IC1-FB), 5 → VIN, 6 → Net-(IC1-BOOT) | Primary device in power supply/switching converter/tps563201 | [B1](../../../functional_block_power_supply_switching_converter_tps563201/example/example_0001/README.md) |
| U2 | AP2112K-3.3 | 1 → +5V, 2 → GND, 3 → +5V, 5 → 3.3V | Primary device in power supply/linear regulator/ap2112k | [B7](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0001/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
