<!-- atlas-category:start -->
# Reset bias resistor · Electrolama 12-pin SPI TPM A1

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0248 · af098b

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_electrolama_tpm_modules_tpm_module_12pin_spi_current/README.md) · [Board pattern](../../../board_pattern_security_module_spi/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_electrolama_tpm_modules_tpm_module_12pin_spi_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R3 | 10k | 1 → VDD, 2 → RESET | Reset connected to VDD | [B3](../../../functional_block_communication_handshake_spi_tpm_pullups/example/example_0001/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
