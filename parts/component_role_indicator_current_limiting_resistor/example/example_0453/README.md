<!-- atlas-category:start -->
# LED current-limiting resistor · Adafruit Pi UART USB Micro

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0453 · 8be6d6

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_adafruit_adafruit_pi_uart_pcb_adafruit_pi_uart_usb_micro_current/README.md) · [Board pattern](../../../board_pattern_usb_uart_raspberry_pi/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_pi_uart_pcb_adafruit_pi_uart_usb_micro_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 2.2K | 1 → N$1, 2 → 3.3V | Only D1 and R1 share N$1 | [B3](../../../functional_block_indicator_activity/example/example_0196/README.md) |
| R2 | 2.2K | 1 → N$5, 2 → 3.3V | Only D2 and R2 share N$5 | [B4](../../../functional_block_indicator_activity/example/example_0197/README.md) |
| R3 | 10K | 1 → N$15, 2 → N$12 | Only D3 and R3 share N$15 | [B2](../../../functional_block_indicator_activity/example/example_0195/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
