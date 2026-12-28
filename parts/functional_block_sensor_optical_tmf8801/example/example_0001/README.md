<!-- block-examples:start -->
# Optical sensor · TMF8801 · Example 1

[functional_block_sensor_optical_tmf8801](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_bd32da

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit TMF8801 Time of Flight Sensor · bd32da](../../../oomp_project_github_adafruit_adafruit_tmf8801_time_of_flight_distance_sensor_pcb_adafruit_tmf8801_time_of_flight_sensor_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bd32da&block=B6) | layout_001 | U2, C1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on bd32da B6">](circuit.svg)

Diagram from bd32da · B6. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| bd32da | U2 · VDD | Local bypass · C1 0.1uF · 3.3V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bd32da&block=B6) |
| bd32da | U2 · VDD | Local bypass · C2 0.1uF · 3.3V to GND (inferred, 1.68 mm) | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bd32da&block=B12) |

## Components

TMF8801, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad)

First listed board · [bd32da analysis](../../../../parts/oomp_project_github_adafruit_adafruit_tmf8801_time_of_flight_distance_sensor_pcb_adafruit_tmf8801_time_of_flight_sensor_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_optical_tmf8801_adafruit_adaf_bd32da`
<!-- block-examples:end -->
