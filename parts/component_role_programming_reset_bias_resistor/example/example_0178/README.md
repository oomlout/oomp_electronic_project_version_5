<!-- atlas-category:start -->
# Reset bias resistor · TPM Module 14 Pin LPC

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0178 · 79e3a5

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_electrolama_tpm_modules_tpm_module_14pin_lpc_current/README.md) · [Board pattern](../../../board_pattern_security_lpc/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_electrolama_tpm_modules_tpm_module_14pin_lpc_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 10k | 1 → VDD, 2 → LPC_RESET | Reset connected to VDD | [B1](../../../functional_block_security_trusted_platform_module_lpc_slb9665/example/example_0001/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
