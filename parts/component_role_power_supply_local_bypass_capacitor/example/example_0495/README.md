<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit Metro RP2040

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0495 · 89d7b0

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_metro_rp2040_pcb_adafruit_metro_rp2040_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0012/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_metro_rp2040_pcb_adafruit_metro_rp2040_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C14 | 0.1uF | 1 → GND, 2 → 1.2V | Recorded association with IC2 at DVDD on 1.2V | [B5](../../../functional_block_controller_microcontroller_rp2040/example/example_0013/README.md) |
| C15 | 0.1uF | 1 → GND, 2 → 1.2V | Recorded association with IC2 at DVDD on 1.2V | [B5](../../../functional_block_controller_microcontroller_rp2040/example/example_0013/README.md) |
| C10 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U6 at VCC on 3.3V | [B36](../../../functional_block_memory_flash/example/example_0022/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
