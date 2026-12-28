<!-- block-examples:start -->
# Usb uart · CP210X · Example 6

[functional_block_communication_usb_uart_cp2102](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_0fbcce

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [ESP32 Thing Plus UFL · 0fbcce](../../../oomp_project_github_sparkfun_esp32_thing_plus_u_fl_esp32_thing_plus_ufl_current/README.md#inside-the-board) | [B18](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B18) | layout_001 | U4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 0fbcce B18">](circuit.svg)

Diagram from 0fbcce · B18. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 0fbcce | U4 · VDD | Local bypass · C2 0.1uF · 3.3V to GND (inferred, 1.68 mm) | [B25](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B25) |
| 0fbcce | U4 · VDD | Local bypass · C3 4.7uF · 3.3V to GND (inferred, 2.81 mm) | [B26](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B26) |

## Components

CP210X

First listed board · [0fbcce analysis](../../../../parts/oomp_project_github_sparkfun_esp32_thing_plus_u_fl_esp32_thing_plus_ufl_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_communication_usb_uart_cp2102_sparkfun_spar_0fbcce`
<!-- block-examples:end -->
