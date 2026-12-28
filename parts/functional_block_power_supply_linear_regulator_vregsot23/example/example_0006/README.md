<!-- block-examples:start -->
# Linear regulator · MCP-1.8V · Example 6

[functional_block_power_supply_linear_regulator_vregsot23](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_aa717a

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [SGP30 · aa717a](../../../oomp_project_github_adafruit_adafruit_sgp30_pcb_sgp30_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aa717a&block=B5) | layout_001 | U1, C4, C5 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on aa717a B5">](circuit.svg)

Diagram from aa717a · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| aa717a | U1 · IN | Input bypass · C4 10uF · VCC to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aa717a&block=B5) |
| aa717a | U1 · OUT | Output bypass · C5 10uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aa717a&block=B5) |

## Components

MCP-1.8V, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [aa717a analysis](../../../../parts/oomp_project_github_adafruit_adafruit_sgp30_pcb_sgp30_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_vregsot23_adafruit_adaf_aa717a`
<!-- block-examples:end -->
