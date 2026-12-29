<!-- atlas-category:start -->
# Local bypass capacitor · AVR Pocket Programmer

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0370 · 65e460

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_pocket_avr_programmer_avr_pocket_programmer_current/README.md) · [Board pattern](../../../board_pattern_programming_avr/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_pocket_avr_programmer_avr_pocket_programmer_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 10uF | A → VCC, C → GND | Inferred association with U1 at VCC on VCC | [B6](../../../functional_block_controller_microcontroller_attiny231320/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
