<!-- atlas-category:start -->
# Local bypass capacitor · TPM Module 14 Pin LPC

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0445 · 79e3a5

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_electrolama_tpm_modules_tpm_module_14pin_lpc_current/README.md) · [Board pattern](../../../board_pattern_security_lpc/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_electrolama_tpm_modules_tpm_module_14pin_lpc_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 4u7 | 1 → VDD, 2 → GND | Recorded association with IC1 at VDD on VDD | [B1](../../../functional_block_security_trusted_platform_module_lpc_slb9665/example/example_0001/README.md) |
| C2 | 100n | 1 → VDD, 2 → GND | Recorded association with IC1 at VDD on VDD | [B1](../../../functional_block_security_trusted_platform_module_lpc_slb9665/example/example_0001/README.md) |
| C3 | 100n | 1 → VDD, 2 → GND | Recorded association with IC1 at VDD on VDD | [B1](../../../functional_block_security_trusted_platform_module_lpc_slb9665/example/example_0001/README.md) |
| C4 | 100n | 1 → VDD, 2 → GND | Recorded association with IC1 at VDD on VDD | [B1](../../../functional_block_security_trusted_platform_module_lpc_slb9665/example/example_0001/README.md) |
| C5 | 100n | 1 → VDD, 2 → GND | Recorded association with IC1 at VDD on VDD | [B1](../../../functional_block_security_trusted_platform_module_lpc_slb9665/example/example_0001/README.md) |
| C6 | 100n | 1 → VDD, 2 → GND | Recorded association with IC1 at VDD on VDD | [B1](../../../functional_block_security_trusted_platform_module_lpc_slb9665/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
