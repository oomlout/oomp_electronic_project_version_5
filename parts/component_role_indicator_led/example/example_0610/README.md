<!-- atlas-category:start -->
# Indicator LED · Adafruit CP2102N Friend

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0610 · aa39e5

Shows power, activity or state.

[Board overview](../../../oomp_project_github_adafruit_adafruit_cp2102_n_friend_pcb_adafruit_cp2102_n_friend_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_uart/example/example_0018/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_cp2102_n_friend_pcb_adafruit_cp2102_n_friend_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D1 | RED | A → Net-(D1-PadA), C → Net-(IC1-GPIO0/TXLED) | Two-terminal LED in an indicator circuit | [B5](../../../functional_block_indicator_activity_dual_gpio/example/example_0001/README.md) |
| D2 | GREEN | A → Net-(D2-PadA), C → Net-(IC1-GPIO1/RXLED) | Two-terminal LED in an indicator circuit | [B5](../../../functional_block_indicator_activity_dual_gpio/example/example_0001/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
