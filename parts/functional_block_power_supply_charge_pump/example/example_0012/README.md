<!-- block-examples:start -->
# Charge pump · AP3602 · Example 12

[functional_block_power_supply_charge_pump](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_9df1fd

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit RP2350 HSTX to DVI Adapter · 9df1fd](../../../oomp_project_github_adafruit_adafruit_rp2350_hstx_to_dvi_adapter_pcb_adafruit_rp2350_hstx_to_dvi_adapter_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9df1fd&block=B1) | layout_001 | U4, C21, C16, C19, C26, C28 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 9df1fd B1">](circuit.svg)

Diagram from 9df1fd · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 9df1fd | U4 · VIN | Input bypass · C19 10uF/16V · 3.3V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9df1fd&block=B1) |
| 9df1fd | U4 · VIN | Input bypass · C28 0.1uF · 3.3V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9df1fd&block=B1) |

## Components

AP3602, [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad)

First listed board · [9df1fd analysis](../../../../parts/oomp_project_github_adafruit_adafruit_rp2350_hstx_to_dvi_adapter_pcb_adafruit_rp2350_hstx_to_dvi_adapter_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_charge_pump_adafruit_adaf_9df1fd`
<!-- block-examples:end -->
