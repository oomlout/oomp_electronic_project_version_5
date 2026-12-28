<!-- block-examples:start -->
# Led driver · TLC59711 · Example 1

[functional_block_lighting_led_driver_tlc59711](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_fd5afe

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [adafruit tlc59711 · fd5afe](../../../oomp_project_github_adafruit_adafruit_tlc59711_breakout_pcb_adafruit_tlc59711_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd5afe&block=B1) | layout_001 | IC1, R3, C1, C2, C4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on fd5afe B1">](circuit.svg)

Diagram from fd5afe · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| fd5afe | IC1 · VCC | Local bypass · C2 1uF/50V · +15V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd5afe&block=B1) |
| fd5afe | IC1 · VCC | Local bypass · C4 220uF+ · +15V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd5afe&block=B1) |

## Components

TLC59711, [electronic_resistor_0805_3300_ohm](https://oom.lt/electronic_resistor_0805_3300_ohm), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_1_micro_farad](https://oom.lt/electronic_capacitor_0805_1_micro_farad), 220uF+

First listed board · [fd5afe analysis](../../../../parts/oomp_project_github_adafruit_adafruit_tlc59711_breakout_pcb_adafruit_tlc59711_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_lighting_led_driver_tlc59711_adafruit_adaf_fd5afe`
<!-- block-examples:end -->
