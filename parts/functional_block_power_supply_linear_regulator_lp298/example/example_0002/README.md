<!-- block-examples:start -->
# Linear regulator · LP298XS · Example 2

[functional_block_power_supply_linear_regulator_lp298](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_cf81ae

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [MicroSD Breakout · cf81ae](../../../oomp_project_github_adafruit_micro_sd_breakout_board_microsd_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cf81ae&block=B2) | layout_001 | IC2, C2, C1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on cf81ae B2">](circuit.svg)

Diagram from cf81ae · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| cf81ae | IC2 · VIN | Input bypass · C2 0.1uF · VCC to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cf81ae&block=B2) |
| cf81ae | IC2 · VOUT | Output bypass · C1 10uF/10V · +3V3 to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cf81ae&block=B2) |

## Components

LP298XS, [electronic_capacitor_0805_100_nano_farad](https://oom.lt/electronic_capacitor_0805_100_nano_farad), 10uF/10V

First listed board · [cf81ae analysis](../../../../parts/oomp_project_github_adafruit_micro_sd_breakout_board_microsd_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_lp298_adafruit_adaf_cf81ae`
<!-- block-examples:end -->
