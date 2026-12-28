<!-- atlas-category:start -->
# Indicator LED · Adafruit Bluefruit LE USB Friend

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0422 · 764437

Shows power, activity or state.

[Board overview](../../../oomp_project_github_adafruit_adafruit_bluefruit_le_usb_friend_and_sniffer_pcb_adafruit_bluefruit_le_usb_friend_current/README.md) · [Board pattern](../../../board_pattern_radio_bluetooth_usb/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_bluefruit_le_usb_friend_and_sniffer_pcb_adafruit_bluefruit_le_usb_friend_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| LED1 | YELLOW | A → Net-(LED1-PadA), C → Net-(U2-CBUS2/TXLED) | Two-terminal LED in an indicator circuit | [B4](../../../functional_block_indicator_activity/example/example_0165/README.md) |
| LED2 | GREEN | A → Net-(LED2-PadA), C → Net-(U2-CBUS1/RXLED) | Two-terminal LED in an indicator circuit | [B2](../../../functional_block_indicator_activity/example/example_0163/README.md) |
| LED3 | RED | A → Net-(LED3-PadA), C → GND | Two-terminal LED in an indicator circuit | [B3](../../../functional_block_indicator_activity/example/example_0164/README.md) |
| LED4 | BLUE | A → Net-(LED4-PadA), C → GND | Two-terminal LED in an indicator circuit | [B1](../../../functional_block_indicator_activity/example/example_0162/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
