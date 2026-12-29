<!-- atlas-category:start -->
# Local bypass capacitor · Qwiic GPIO

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0686 · bb13ba

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_gpio_qwiic_gpio_current/README.md) · [Board pattern](../../../board_pattern_interface_io_expander/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_gpio_qwiic_gpio_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C4 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U3 at VCC on 3.3V | [B1](../../../functional_block_communication_io_expander_tca9534/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
