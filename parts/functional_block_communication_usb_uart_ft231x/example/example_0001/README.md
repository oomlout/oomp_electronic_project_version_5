<!-- block-examples:start -->
# Usb uart · FT231XS-U · Example 1

[functional_block_communication_usb_uart_ft231x](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_82a277

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Console Block · 82a277](../../../oomp_project_github_sparkfun_edison_console_block_console_block_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82a277&block=B4) | layout_001 | U2, R1, R2, C3, C4, R6, R7, C1, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 82a277 B4">](circuit.svg)

Diagram from 82a277 · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 82a277 | U2 · VCCIO | Local bypass · C1 0.1uF · 1.8V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82a277&block=B4) |
| 82a277 | U2 · VCC | Local bypass · C2 0.1uF · 5V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82a277&block=B4) |

## Components

FT231XS-U, [electronic_resistor_0603_27_ohm](https://oom.lt/electronic_resistor_0603_27_ohm), [electronic_resistor_0603_27_ohm](https://oom.lt/electronic_resistor_0603_27_ohm), [electronic_capacitor_0603_47_pico_farad](https://oom.lt/electronic_capacitor_0603_47_pico_farad), [electronic_capacitor_0603_47_pico_farad](https://oom.lt/electronic_capacitor_0603_47_pico_farad), [electronic_resistor_0603_100_ohm](https://oom.lt/electronic_resistor_0603_100_ohm), [electronic_resistor_0603_100_ohm](https://oom.lt/electronic_resistor_0603_100_ohm), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad)

First listed board · [82a277 analysis](../../../../parts/oomp_project_github_sparkfun_edison_console_block_console_block_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_communication_usb_uart_ft231x_sparkfun_spar_82a277`
<!-- block-examples:end -->
