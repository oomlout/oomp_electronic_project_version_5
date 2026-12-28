<!-- block-examples:start -->
# Switching converter · DC-DC_CONVERTER · Example 1

[functional_block_power_supply_switching_converter_module](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_58af3b

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun DC DC Converter Breakout · 58af3b](../../../oomp_project_github_sparkfun_dc_dc_converter_breakout_spark_fun_dc_dc_converter_breakout_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=58af3b&block=B1) | layout_001 | U1, C2, C1, C3, R2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 58af3b B1">](circuit.svg)

Diagram from 58af3b · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 58af3b | U1 · VIN | Input bypass · C2 22uF-35v · VIN to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=58af3b&block=B1) |
| 58af3b | U1 · VOUT | Output bypass · C1 100uF-25V · VOUT to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=58af3b&block=B1) |
| 58af3b | U1 · VOUT | Output bypass · C3 0.1uF · VOUT to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=58af3b&block=B1) |

## Components

DC-DC_CONVERTER, 22uF-35v, 100uF-25V, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_resistor_0603_100000_ohm](https://oom.lt/electronic_resistor_0603_100000_ohm)

First listed board · [58af3b analysis](../../../../parts/oomp_project_github_sparkfun_dc_dc_converter_breakout_spark_fun_dc_dc_converter_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_switching_converter_module_sparkfun_spar_58af3b`
<!-- block-examples:end -->
