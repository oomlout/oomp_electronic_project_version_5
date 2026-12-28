<!-- atlas-category:start -->
# Local bypass capacitor · cryptocape

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0344 · 5ced6c

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_crypto_cape_cryptocape_current/README.md) · [Board pattern](../../../board_pattern_shield_security/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_crypto_cape_cryptocape_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C10 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U2 at AVCC on 3.3V | [B4](../../../functional_block_controller_microcontroller_atmega328/example/example_0021/README.md) |
| C14 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at VCC on 3.3V | [B4](../../../functional_block_controller_microcontroller_atmega328/example/example_0021/README.md) |
| C13 | 2200pf | 1 → 3.3V, 2 → GND | Inferred association with U1 at VCC on 3.3V | [B12](../../../functional_block_clock_crystal/example/example_0114/README.md) |
| C2 | .1uf | 1 → 3.3V, 2 → GND | Inferred association with U1 at VCC on 3.3V | [B12](../../../functional_block_clock_crystal/example/example_0114/README.md) |
| C5 | .1uf | 1 → 3.3V, 2 → GND | Inferred association with U1 at VCC on 3.3V | [B12](../../../functional_block_clock_crystal/example/example_0114/README.md) |
| C1 | 0.1u | 1 → 3.3V, 2 → GND | Inferred association with U3 at VCC on 3.3V | [B26](../../../functional_block_memory_eeprom/example/example_0010/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
