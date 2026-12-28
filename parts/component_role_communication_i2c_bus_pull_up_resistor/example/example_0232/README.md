<!-- atlas-category:start -->
# I²C bus pull-up resistor · Lily Pad MP3a

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0232 · 7b2a26

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_lily_pad_mp3_player_lily_pad_mp3a_current/README.md) · [Board pattern](../../../board_pattern_audio/example/example_0026/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_lily_pad_mp3_player_lily_pad_mp3a_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R18 | 4.7K | 1 → 3.3V, 2 → TRIG2/SDA | Direct pull-up to 3.3V | [B9](../../../functional_block_communication_i2c_pullups/example/example_0222/README.md) |
| R19 | 4.7K | 1 → 3.3V, 2 → TRIG3/SCL | Direct pull-up to 3.3V | [B9](../../../functional_block_communication_i2c_pullups/example/example_0222/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
