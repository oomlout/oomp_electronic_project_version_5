<!-- atlas-category:start -->
# LED current-limiting resistor · Adafruit Bluefruit LE SPI Friend

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0629 · c0379f

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_adafruit_adafruit_bluefruit_le_spi_friend_pcb_adafruit_bluefruit_le_spi_friend_current/README.md) · [Board pattern](../../../board_pattern_radio_bluetooth/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_bluefruit_le_spi_friend_pcb_adafruit_bluefruit_le_spi_friend_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 2K | 1 → MODE, 2 → Net-(D1-PadA) | Only D1 and R1 share Net-(D1-PadA) | [B3](../../../functional_block_indicator_activity/example/example_0276/README.md) |
| R2 | 2K | 1 → CONNECTED, 2 → Net-(D2-PadA) | Only D2 and R2 share Net-(D2-PadA) | [B2](../../../functional_block_indicator_activity/example/example_0275/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
