<!-- atlas-category:start -->
# Input bypass capacitor · Adafruit RP2350 HSTX to DVI Adapter

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0354 · 9df1fd

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_adafruit_adafruit_rp2350_hstx_to_dvi_adapter_pcb_adafruit_rp2350_hstx_to_dvi_adapter_current/README.md) · [Board pattern](../../../board_pattern_host_shield_dvi/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_rp2350_hstx_to_dvi_adapter_pcb_adafruit_rp2350_hstx_to_dvi_adapter_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C19 | 10uF/16V | 1 → 3.3V, 2 → GND | Recorded association with U4 at VIN on 3.3V | [B1](../../../functional_block_power_supply_charge_pump/example/example_0012/README.md) |
| C28 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U4 at VIN on 3.3V | [B1](../../../functional_block_power_supply_charge_pump/example/example_0012/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
