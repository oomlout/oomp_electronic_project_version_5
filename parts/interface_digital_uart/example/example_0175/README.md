<!-- atlas-category:start -->
# UART · Geiger Counter

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0175 · 510018

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_geiger_counter_geiger_counter_current/README.md) · [Board pattern](../../../board_pattern_radiation_counter/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_geiger_counter_geiger_counter_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 107.95 × 45.72 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP2 | debug | 4 → MCU_TX, 5 → MCU_RX | Signal names on the same connector | [B11](../../../functional_block_connector_header/example/example_1834/README.md) |
| U10 | FT232RL-BASICSSOP | 1 → MCU_RX, 5 → MCU_TX | Signal names on the same device | [B10](../../../functional_block_communication_usb_uart_ft232/example/example_0009/README.md) |
| U8 | ATMEGA328_SMT | 30 → MCU_RX, 31 → MCU_TX | Signal names on the same device | [B7](../../../functional_block_controller_microcontroller_atmega328/example/example_0017/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Geiger Counter](summary.svg)](summary.svg)
<!-- atlas-category:end -->
