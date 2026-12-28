<!-- block-examples:start -->
# Environmental sensor · AHT20 · Example 2

[functional_block_sensor_environmental_aht20](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_f15f3f

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit AHT20 Temperature &amp; Humidity · f15f3f](../../../oomp_project_github_adafruit_adafruit_aht20_pcb_adafruit_aht20_temperature_humidity_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f15f3f&block=B3) | layout_001 | U1, C6, C5 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on f15f3f B3">](circuit.svg)

Diagram from f15f3f · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| f15f3f | U1 · VDD | Local bypass · C5 10uF · VDD to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f15f3f&block=B3) |
| f15f3f | U1 · VDD | Local bypass · C6 0.1uF · VDD to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f15f3f&block=B3) |

## Components

AHT20, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [f15f3f analysis](../../../../parts/oomp_project_github_adafruit_adafruit_aht20_pcb_adafruit_aht20_temperature_humidity_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_environmental_aht20_adafruit_adaf_f15f3f`
<!-- block-examples:end -->
