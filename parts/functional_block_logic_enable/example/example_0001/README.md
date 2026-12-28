<!-- block-examples:start -->
# Enable · SN74LVC1G57DBV · Example 1

[functional_block_logic_enable](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · electrolama / elec_fad230

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [pt1 · fad230](../../../oomp_project_github_electrolama_pt1_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fad230&block=B1) | layout_001 | IC3, R3, C5, R5 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on fad230 B1">](circuit.svg)

Diagram from fad230 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| fad230 | IC3 · VCC | Local bypass · C6 100n · VUSB to GND (inferred, 1.79 mm) | [B19](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fad230&block=B19) |

## Components

[electronic_ic_logic_configurable_multi_function_gate_sot_23_6_texas_instruments_sn74lvc1g57dbvr](https://oom.lt/electronic_ic_logic_configurable_multi_function_gate_sot_23_6_texas_instruments_sn74lvc1g57dbvr), [electronic_resistor_0402_510000_ohm](https://oom.lt/electronic_resistor_0402_510000_ohm), [electronic_capacitor_0402_10_micro_farad](https://oom.lt/electronic_capacitor_0402_10_micro_farad), [electronic_resistor_0402_100000_ohm](https://oom.lt/electronic_resistor_0402_100000_ohm)

First listed board · [fad230 analysis](../../../../parts/oomp_project_github_electrolama_pt1_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_logic_enable_electrolama_elec_fad230`
<!-- block-examples:end -->
