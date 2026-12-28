<!-- block-examples:start -->
# Usb uart · FT231XS · Example 1

[functional_block_communication_usb_uart_ft231xs](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / xbee_explorer / spar_11812

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [XBee Explorer USB · ab2406](../../../oomp_project_github_sparkfun_xbee_explorer_usb_xbee_explorer_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab2406&block=B3) | layout_001 | U4, C5, C6 | pilot |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on ab2406 B3">](circuit.svg)

Diagram from ab2406 · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| ab2406 | U4 · VCC | Local bypass · C5 0.1uF · 5V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab2406&block=B3) |
| ab2406 | U4 · VCCIO | Local bypass · C6 0.1uF · 3V-INT to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab2406&block=B3) |

## Components

FT231XS, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad)

First listed board · [ab2406 analysis](../../../../parts/oomp_project_github_sparkfun_xbee_explorer_usb_xbee_explorer_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_communication_usb_uart_ft231xs_sparkfun_xbee_explorer_spar_11812`
<!-- block-examples:end -->
