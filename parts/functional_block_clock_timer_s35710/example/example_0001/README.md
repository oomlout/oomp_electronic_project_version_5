<!-- block-examples:start -->
# Timer · S-35710 · Example 1

[functional_block_clock_timer_s35710](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_8f0e80

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit S 35710 Breakout · 8f0e80](../../../oomp_project_github_adafruit_adafruit_s_35710_breakout_pcb_adafruit_s_35710_breakout_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8f0e80&block=B1) | layout_001 | IC1, Y1, C1, C3, R4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 8f0e80 B1">](circuit.svg)

Diagram from 8f0e80 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 8f0e80 | IC1 · VDD | Local bypass · C1 0.1uF · VCC to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8f0e80&block=B1) |
| 8f0e80 | IC1 · VDD | Local bypass · C3 10uF · VCC to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8f0e80&block=B1) |

## Components

S-35710, 32.768KHz / 6pF, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_resistor_0603_47000_ohm](https://oom.lt/electronic_resistor_0603_47000_ohm)

First listed board · [8f0e80 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_s_35710_breakout_pcb_adafruit_s_35710_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_clock_timer_s35710_adafruit_adaf_8f0e80`
<!-- block-examples:end -->
