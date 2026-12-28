<!-- block-examples:start -->
# Linear regulator · MIC5219 3.3V · Example 1

[functional_block_power_supply_linear_regulator_3_3_volt_mic5219](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / xbee_explorer / spar_11812

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [XBee Explorer USB · ab2406](../../../oomp_project_github_sparkfun_xbee_explorer_usb_xbee_explorer_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab2406&block=B5) | [layout_001](layout_001/README.md) | U3, C1, C7 | pilot |
| [XBee Explorer Dongle · cd881f](../../../oomp_project_github_sparkfun_xbee_explorer_dongle_xbee_explorer_dongle_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cd881f&block=B5) | [layout_002](layout_002/README.md) | U3, C1, C2 | pilot |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on ab2406 B5">](circuit.svg)

Diagram from ab2406 · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| ab2406 | U3 · OUT | Output bypass · C1 10uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab2406&block=B5) |
| ab2406 | U3 · OUT | Output bypass · C7 0.1uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab2406&block=B5) |
| cd881f | U3 · OUT | Output bypass · C1 10uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cd881f&block=B5) |
| cd881f | U3 · OUT | Output bypass · C2 0.1uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cd881f&block=B5) |

## Components

MIC5219 3.3V, [electronic_capacitor_1206_10_micro_farad](https://oom.lt/electronic_capacitor_1206_10_micro_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad)

First listed board · [ab2406 analysis](../../../../parts/oomp_project_github_sparkfun_xbee_explorer_usb_xbee_explorer_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_3_3_volt_mic5219_sparkfun_xbee_explorer_spar_11812`
<!-- block-examples:end -->
