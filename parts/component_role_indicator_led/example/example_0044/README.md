<!-- atlas-category:start -->
# Indicator LED · Adafruit Pi UART USB C

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0044 · 0d8397

Shows power, activity or state.

[Board overview](../../../oomp_project_github_adafruit_adafruit_pi_uart_pcb_adafruit_pi_uart_usb_c_current/README.md) · [Board pattern](../../../board_pattern_usb_uart_raspberry_pi/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_pi_uart_pcb_adafruit_pi_uart_usb_c_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D1 | RED | A → 3.3V, C → Net-(R1A-2) | Two-terminal LED in an indicator circuit | [B11](../../../functional_block_indicator_status/example/example_0107/README.md) |
| D2 | YELLOW | A → 3.3V, C → Net-(R1B-2) | Two-terminal LED in an indicator circuit | [B12](../../../functional_block_indicator_status/example/example_0108/README.md) |
| D3 | GREEN | A → Net-(D3-PadA), C → GND | Two-terminal LED in an indicator circuit | [B3](../../../functional_block_indicator_status_power/example/example_0006/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
