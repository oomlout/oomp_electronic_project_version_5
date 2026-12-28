<!-- atlas-category:start -->
# Local bypass capacitor · Metro Mini 328 STEMMA QT

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0703 · c07e74

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_metro_328_pcb_metro_mini_328_stemma_qt_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0024/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_metro_328_pcb_metro_mini_328_stemma_qt_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C10 | 0.1uF | 1 → GND, 2 → VCCIO | Recorded association with U2 at VCC on VCCIO | [B6](../../../functional_block_controller_microcontroller_atmega328/example/example_0006/README.md) |
| C6 | 0.1uF | 1 → GND, 2 → VCCIO | Recorded association with U2 at AVCC on VCCIO | [B6](../../../functional_block_controller_microcontroller_atmega328/example/example_0006/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
