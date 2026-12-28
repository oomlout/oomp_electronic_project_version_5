<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit LTC4311 I2 C Extender

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0403 · 6f33b2

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ltc4311_pcb_adafruit_ltc4311_i2_c_extender_current/README.md) · [Board pattern](../../../board_pattern_interface_i2c/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ltc4311_pcb_adafruit_ltc4311_i2_c_extender_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 0.1uF | 1 → VCC, 2 → GND | Inferred association with IC1 at VCC on VCC | [B3](../../../functional_block_communication_i2c_accelerator/example/example_0001/README.md) |
| C3 | 10uF | 1 → VCC, 2 → GND | Inferred association with IC1 at VCC on VCC | [B3](../../../functional_block_communication_i2c_accelerator/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
