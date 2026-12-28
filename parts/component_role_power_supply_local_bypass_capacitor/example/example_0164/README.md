<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit QT2040 Trinkey

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0164 · 2b7d51

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_trinkey_qt2040_pcb_adafruit_qt2040_trinkey_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_i2c/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_trinkey_qt2040_pcb_adafruit_qt2040_trinkey_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C11 | 0.1uF | 1 → GND, 2 → 1.2V | Recorded association with IC2 at DVDD on 1.2V | [B6](../../../functional_block_controller_microcontroller_rp2040/example/example_0007/README.md) |
| C7 | 0.1uF | 1 → GND, 2 → 1.2V | Recorded association with IC2 at DVDD on 1.2V | [B6](../../../functional_block_controller_microcontroller_rp2040/example/example_0007/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
