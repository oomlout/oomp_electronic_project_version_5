<!-- block-examples:start -->
# Microcontroller · ATmega328 · Example 35

[functional_block_controller_microcontroller_atmega328](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_bda88a

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Mr Roboto · bda88a](../../../oomp_project_github_sparkfun_mr_roboto_mr_roboto_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bda88a&block=B5) | layout_001 | U1, C3 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on bda88a B5">](circuit.svg)

Diagram from bda88a · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| bda88a | U1 · AVCC | Local bypass · C10 0.1uF · VCC to GND (inferred, 3.32 mm) | [B17](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bda88a&block=B17) |
| bda88a | U1 · AVCC | Local bypass · C3 0.1uF · VCC to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bda88a&block=B5) |

## Components

ATmega328, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad)

First listed board · [bda88a analysis](../../../../parts/oomp_project_github_sparkfun_mr_roboto_mr_roboto_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_controller_microcontroller_atmega328_sparkfun_spar_bda88a`
<!-- block-examples:end -->
