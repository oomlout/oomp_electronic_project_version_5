<!-- block-examples:start -->
# Linear regulator · lm7805 · Example 4

[functional_block_power_supply_linear_regulator_lm7805](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_a16cb4_b2

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [teensy pedal example · a16cb4](../../../oomp_project_github_sparkfun_proto_pedal_teensy_pedal_example_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a16cb4&block=B2) | layout_001 | U1, C1, C3 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on a16cb4 B2">](circuit.svg)

Diagram from a16cb4 · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| a16cb4 | U1 · IN | Input bypass · C1 10uf · VCC to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a16cb4&block=B2) |
| a16cb4 | U1 · OUT | Output bypass · C3 10uf · 5V to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a16cb4&block=B2) |

## Components

lm7805, 10uf, 10uf

First listed board · [a16cb4 analysis](../../../../parts/oomp_project_github_sparkfun_proto_pedal_teensy_pedal_example_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_lm7805_sparkfun_spar_a16cb4_b2`
<!-- block-examples:end -->
