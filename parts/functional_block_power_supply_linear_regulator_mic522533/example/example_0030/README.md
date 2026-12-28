<!-- block-examples:start -->
# Linear regulator · MIC5225-3.3V · Example 30

[functional_block_power_supply_linear_regulator_mic522533](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_ddf756

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit FXOS8700 FXAS21002 9 Do F Breakout · ddf756](../../../oomp_project_github_adafruit_adafruit_fxos8700_fxas21002_9_do_f_breakout_pcb_adafruit_fxos8700_fxas21002_9_do_f_breakout_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ddf756&block=B3) | layout_001 | U1, C1, C6 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on ddf756 B3">](circuit.svg)

Diagram from ddf756 · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| ddf756 | U1 · IN | Input bypass · C1 10µF · VIN to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ddf756&block=B3) |
| ddf756 | U1 · OUT | Output bypass · C6 10µF · 3.3V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ddf756&block=B3) |

## Components

MIC5225-3.3V, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [ddf756 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_fxos8700_fxas21002_9_do_f_breakout_pcb_adafruit_fxos8700_fxas21002_9_do_f_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic522533_adafruit_adaf_ddf756`
<!-- block-examples:end -->
