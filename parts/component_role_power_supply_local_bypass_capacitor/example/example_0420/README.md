<!-- atlas-category:start -->
# Local bypass capacitor · Micro Mod RP2040 Processor Board

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0420 · 73492a

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_processor_rp2040_micro_mod_rp2040_processor_board_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_micromod/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_processor_rp2040_micro_mod_rp2040_processor_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C29 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U3 at VDDIO on 3.3V | [B2](../../../functional_block_controller_microcontroller_rp2040/example/example_0022/README.md) |
| C4 | 2.2uF | 1 → 3.3V, 2 → GND | Inferred association with U3 at VDDIO on 3.3V | [B2](../../../functional_block_controller_microcontroller_rp2040/example/example_0022/README.md) |
| C5 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U3 at VDDIO on 3.3V | [B2](../../../functional_block_controller_microcontroller_rp2040/example/example_0022/README.md) |
| C6 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U3 at VDDIO on 3.3V | [B2](../../../functional_block_controller_microcontroller_rp2040/example/example_0022/README.md) |
| C7 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U3 at VDDIO on 3.3V | [B2](../../../functional_block_controller_microcontroller_rp2040/example/example_0022/README.md) |
| C8 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U3 at VDDIO on 3.3V | [B2](../../../functional_block_controller_microcontroller_rp2040/example/example_0022/README.md) |
| C9 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U3 at VDDIO on 3.3V | [B2](../../../functional_block_controller_microcontroller_rp2040/example/example_0022/README.md) |
| C2 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U2 at VCC on 3.3V | [B16](../../../functional_block_interface_usb_switch/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
