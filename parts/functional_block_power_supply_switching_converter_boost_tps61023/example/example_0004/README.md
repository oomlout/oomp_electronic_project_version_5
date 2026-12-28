<!-- block-examples:start -->
# Switching converter · TPS61023 · Example 4

[functional_block_power_supply_switching_converter_boost_tps61023](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_e2dc2f

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [BLM Badge · e2dc2f](../../../oomp_project_github_adafruit_blm_badge_pcb_blm_badge_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2dc2f&block=B2) | layout_001 | IC1, L1, R3, R7 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on e2dc2f B2">](circuit.svg)

Diagram from e2dc2f · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| e2dc2f | IC1 · VIN | Input bypass · C5 10uF · VBAT to GND (inferred, 1.91 mm) | [B18](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2dc2f&block=B18) |
| e2dc2f | IC1 · VIN | Input bypass · C7 10uF · VBAT to GND (inferred, 2.74 mm) | [B20](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2dc2f&block=B20) |
| e2dc2f | IC1 · VOUT | Output bypass · C6 10uF · 3.3V to GND (inferred, 1.79 mm) | [B19](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2dc2f&block=B19) |

## Components

TPS61023, 1uH, 450K, [electronic_resistor_0603_100000_ohm](https://oom.lt/electronic_resistor_0603_100000_ohm)

First listed board · [e2dc2f analysis](../../../../parts/oomp_project_github_adafruit_blm_badge_pcb_blm_badge_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_switching_converter_boost_tps61023_adafruit_adaf_e2dc2f`
<!-- block-examples:end -->
