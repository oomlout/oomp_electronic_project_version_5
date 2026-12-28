<!-- block-examples:start -->
# Linear regulator · MIC5219 · Example 13

[functional_block_power_supply_linear_regulator_mic5219](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_e4f940

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Open Segment · e4f940](../../../oomp_project_github_sparkfun_open_segment_open_segment_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4f940&block=B5) | [layout_001](layout_001/README.md) | U1, C13 | proposed |
| [Spark Fun Pro Micro · 9b1a52](../../../oomp_project_github_sparkfun_pro_micro_spark_fun_pro_micro_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b1a52&block=B6) | [layout_002](layout_002/README.md) | U2, C13 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on e4f940 B5">](circuit.svg)

Diagram from e4f940 · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| e4f940 | U1 · OUT | Output bypass · C13 10uF · VCC to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4f940&block=B5) |
| 9b1a52 | U2 · OUT | Output bypass · C13 10uF · VCC to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b1a52&block=B6) |

## Components

MIC5219, [electronic_capacitor_1206_10_micro_farad](https://oom.lt/electronic_capacitor_1206_10_micro_farad)

First listed board · [e4f940 analysis](../../../../parts/oomp_project_github_sparkfun_open_segment_open_segment_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic5219_sparkfun_spar_e4f940`
<!-- block-examples:end -->
