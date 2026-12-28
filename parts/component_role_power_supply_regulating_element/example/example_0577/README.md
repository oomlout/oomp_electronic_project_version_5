<!-- atlas-category:start -->
# Regulating element · Adafruit High Voltage UPDI Friend

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0577 · b4da2b

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_adafruit_high_voltage_updi_friend_pcb_adafruit_high_voltage_updi_friend_current/README.md) · [Board pattern](../../../board_pattern_programmer_updi/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_high_voltage_updi_friend_pcb_adafruit_high_voltage_updi_friend_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U2 | AP2112K-3.3 | 1 → VBUS, 2 → GND, 3 → VBUS, 5 → 3.3V | Primary device in power supply/linear regulator/ap2112k | [B6](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0049/README.md) |
| U3 | MT3608 | 1 → Net-(L1-2), 2 → GND, 3 → FB, 4 → VBUS, 5 → VBUS | Primary device in power supply/switching converter/boost/mt3608 | [B1](../../../functional_block_power_supply_switching_converter_boost_mt3608/example/example_0001/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
