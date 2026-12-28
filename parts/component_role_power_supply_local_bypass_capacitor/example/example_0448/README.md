<!-- atlas-category:start -->
# Local bypass capacitor · cryptoshield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0448 · 7a87b0

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_crypto_shield_cryptoshield_current/README.md) · [Board pattern](../../../board_pattern_security_shield_i2c/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_crypto_shield_cryptoshield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U7 at VCC on 3.3V | [B4](../../../functional_block_clock_realtime_ds3231/example/example_0006/README.md) |
| C10 | .1uf | 1 → 3.3V, 2 → GND | Inferred association with U2 at VCC on 3.3V | [B13](../../../functional_block_clock_oscillator/example/example_0008/README.md) |
| C11 | .1uf | 1 → 3.3V, 2 → GND | Inferred association with U2 at VCC on 3.3V | [B13](../../../functional_block_clock_oscillator/example/example_0008/README.md) |
| C4 | .1uf | 1 → 3.3V, 2 → GND | Inferred association with U6 at VCC1 on 3.3V | [B37](../../../functional_block_security_tpm_at97sc3204t/example/example_0001/README.md) |
| C5 | 2200pf | 1 → 3.3V, 2 → GND | Inferred association with U6 at VCC1 on 3.3V | [B37](../../../functional_block_security_tpm_at97sc3204t/example/example_0001/README.md) |
| C9 | 2200pf | 1 → 3.3V, 2 → GND | Inferred association with U6 at VCC2 on 3.3V | [B37](../../../functional_block_security_tpm_at97sc3204t/example/example_0001/README.md) |
| C2 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U9 at VCC on 3.3V | [B35](../../../functional_block_security_authentication_atecc108/example/example_0001/README.md) |
| C3 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U8 at VCC on 3.3V | [B36](../../../functional_block_security_authentication_atsha204/example/example_0001/README.md) |
| C7 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U5 at VCC on 3.3V | [B22](../../../functional_block_memory_eeprom_ataes132/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
