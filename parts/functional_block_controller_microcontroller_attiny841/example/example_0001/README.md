<!-- block-examples:start -->
# Microcontroller · ATTINY841-ARDUINO_QFN20M1 · Example 1

[functional_block_controller_microcontroller_attiny841](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_fb2b56

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Dual Port Logging Shield · fb2b56](../../../oomp_project_github_sparkfun_thing_plus_dual_port_logging_shield_dual_port_logging_shield_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fb2b56&block=B6) | layout_001 | U3, C13, C22 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on fb2b56 B6">](circuit.svg)

Diagram from fb2b56 · B6. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| fb2b56 | U3 · VCC | Local bypass · C13 0.1uF · VCC to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fb2b56&block=B6) |
| fb2b56 | U3 · VCC | Local bypass · C22 10uF · VCC to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fb2b56&block=B6) |

## Components

ATTINY841-ARDUINO_QFN20M1, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_10_micro_farad](https://oom.lt/electronic_capacitor_0402_10_micro_farad)

First listed board · [fb2b56 analysis](../../../../parts/oomp_project_github_sparkfun_thing_plus_dual_port_logging_shield_dual_port_logging_shield_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_controller_microcontroller_attiny841_sparkfun_spar_fb2b56`
<!-- block-examples:end -->
