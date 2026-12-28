<!-- block-examples:start -->
# Linear regulator · RT9193 · Example 8

[functional_block_power_supply_linear_regulator_rt9193](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_ef6f1a

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Si5351 A · ef6f1a](../../../oomp_project_github_adafruit_adafruit_si5351_a_clock_generator_breakout_pcb_adafruit_si5351_a_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef6f1a&block=B3) | layout_001 | U2, C3, C5 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on ef6f1a B3">](circuit.svg)

Diagram from ef6f1a · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| ef6f1a | U2 · IN | Input bypass · C5 10µF · VIN to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef6f1a&block=B3) |
| ef6f1a | U2 · OUT | Output bypass · C3 10µF · VDD to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef6f1a&block=B3) |

## Components

RT9193, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [ef6f1a analysis](../../../../parts/oomp_project_github_adafruit_adafruit_si5351_a_clock_generator_breakout_pcb_adafruit_si5351_a_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_rt9193_adafruit_adaf_ef6f1a`
<!-- block-examples:end -->
