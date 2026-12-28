<!-- atlas-category:start -->
# Regulating element · Adafruit MEMENTO Camera Board

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0419 · 85c8a3

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_adafruit_memento_pcb_adafruit_memento_camera_board_current/README.md) · [Board pattern](../../../board_pattern_camera_digital/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_memento_pcb_adafruit_memento_camera_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC2 | TLV62569 | 1 → VHIGH, 2 → GND, 3 → Net-(IC2-SW), 4 → VHIGH, 5 → FB | Primary device in power supply/switching converter/tlv62569 | [B107](../../../functional_block_power_supply_switching_converter_tlv62569/example/example_0001/README.md) |
| U1 | TLV74328 | 1 → VPWR, 2 → GND, 3 → VPWR, 5 → 2.8V | Primary device in power supply/linear regulator | [B12](../../../functional_block_power_supply_linear_regulator/example/example_0011/README.md) |
| U5 | TLV74315 | 1 → VPWR, 2 → GND, 3 → VPWR, 5 → 1.5V | Primary device in power supply/linear regulator | [B11](../../../functional_block_power_supply_linear_regulator/example/example_0010/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
