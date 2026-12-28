<!-- block-examples:start -->
# Microcontroller · ATMEGA328P · Example 21

[functional_block_controller_microcontroller_atmega328](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_5ced6c

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [cryptocape · 5ced6c](../../../oomp_project_github_sparkfun_crypto_cape_cryptocape_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B4) | layout_001 | U2, C14 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 5ced6c B4">](circuit.svg)

Diagram from 5ced6c · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 5ced6c | U2 · AVCC | Local bypass · C10 0.1uF · 3.3V to GND (inferred, 2.06 mm) | [B31](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B31) |
| 5ced6c | U2 · VCC | Local bypass · C14 0.1uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B4) |

## Components

ATMEGA328P, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad)

First listed board · [5ced6c analysis](../../../../parts/oomp_project_github_sparkfun_crypto_cape_cryptocape_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_controller_microcontroller_atmega328_sparkfun_spar_5ced6c`
<!-- block-examples:end -->
