<!-- block-examples:start -->
# Usb uart · CP2102N-24 · Example 1

[functional_block_communication_usb_uart_cp2102n](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_aa39e5

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit CP2102N Friend · aa39e5](../../../oomp_project_github_adafruit_adafruit_cp2102_n_friend_pcb_adafruit_cp2102_n_friend_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aa39e5&block=B2) | layout_001 | IC1, C1, C3, C4, C2, C5 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on aa39e5 B2">](circuit.svg)

Diagram from aa39e5 · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| aa39e5 | IC1 · VDD | Local bypass · C1 0.1uF · 3.3V to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aa39e5&block=B2) |
| aa39e5 | IC1 · VDD | Local bypass · C3 10uF · 3.3V to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aa39e5&block=B2) |

## Components

CP2102N-24, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [aa39e5 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_cp2102_n_friend_pcb_adafruit_cp2102_n_friend_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_communication_usb_uart_cp2102n_adafruit_adaf_aa39e5`
<!-- block-examples:end -->
